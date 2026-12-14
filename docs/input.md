# Input

A scene reads the keyboard and the mouse in two ways:

- **Input hooks** are functions of the scene that easel calls once per event: a key press, a click.
  They suit *actions*: open a menu, fire, press a button.
- **Polling** asks `Keyboard` and `Mouse` for the state at this moment, usually in `onUpdate`.
  It suits what lasts as long as a key is held: moving, aiming.

```
from easel import Scene, run, push;
from easel.input import Keyboard;

class Game : Scene {
    public:
    function onUpdate() {
        if Keyboard.isDown("ArrowLeft") then player.move(-4, 0);    # polling: held
    }

    function onKeyDown(key) {
        if key == "p" then push(Pause);                             # hook: pressed once
    }
}
```

- [Input hooks](#input-hooks)
- [Key names](#key-names)
- [Polling: Keyboard and Mouse](#polling-keyboard-and-mouse)
- [Buttons](#buttons)
- [Text input](#text-input)

## Input hooks

| Hook | Called when |
|---|---|
| `onKeyDown(key)` | a key is pressed, and again and again while it is held (key repeat) |
| `onKeyUp(key)` | a key is released |
| `onMouseDown(button, x, y)` | a mouse button is pressed at (x, y) |
| `onMouseUp(button, x, y)` | a mouse button is released at (x, y) |
| `onMouseMove(x, y)` | the mouse moves to (x, y) |
| `onResize(width, height)` | the canvas changes its size |

`button` is `"left"`, `"middle"` or `"right"` (`Mouse.LEFT` and `Mouse.RIGHT` are the first and
the last). Only the scene on top gets the events.

A hook gets every event, also a key that is pressed and released between two frames, which
polling in `onUpdate` would miss. While the hook runs, `Keyboard` and `Mouse` already know about
the event: in `onKeyDown`, `Keyboard.isDown("Shift")` says whether Shift is held, for shortcuts:

```
function onKeyDown(key) {
    if key == "s" and Keyboard.isDown("Control") then save();
}
```

## Key names

A key is the character it types (`"a"`, `"A"`, `"1"`, `"?"`, `" "` for the space bar), or the name
of a key that types none:

| Keys | Names |
|---|---|
| Control keys | `"Enter"`, `"Escape"`, `"Backspace"`, `"Tab"`, `"Delete"`, `"Insert"` |
| Arrows | `"ArrowLeft"`, `"ArrowRight"`, `"ArrowUp"`, `"ArrowDown"` |
| Navigation | `"Home"`, `"End"`, `"PageUp"`, `"PageDown"` |
| Modifiers | `"Shift"`, `"Control"`, `"Alt"`, `"AltGraph"`, `"Meta"`, `"CapsLock"` |
| Function keys | `"F1"` to `"F12"` |

Since a letter key is named by the character it types, `"a"` and `"A"` (with Shift) are different
keys.

## Polling: Keyboard and Mouse

```
from easel.input import Keyboard, Mouse;
```

| Function | Result |
|---|---|
| `Keyboard.isDown(key)` | whether the key is held now |
| `Keyboard.wasReleased(key)` | whether the key was pressed and is up again |
| `Mouse.isDown(button="left")` | whether the mouse button is held now |
| `Mouse.position()` | the position `[x, y]` of the mouse; `[-10, -10]` before it moved |
| `Mouse.x()`, `Mouse.y()` | the coordinates of the position |
| `Mouse.isMoving()` | whether the mouse moved recently |
| `Mouse.hasLeft()` | whether the mouse left the canvas since the last call |

When another scene starts or the scene on top changes, `Keyboard` and `Mouse` forget the keys and
buttons that are held: a click that closed a dialog is not a click in the scene below.

## Buttons

A button is a shape and a click on it: `contains` says whether a point is in a shape.

```
from easel import Scene, run, push;
from easel.shapes import Rectangle, Text;

class Menu : Scene {
    private:
    var start;

    public:
    function onCreate() {
        start = Rectangle(100, 100, 200, 50, 0.2, 0.5, 0.2);
        Text(200, 130, "start", 1, 1, 1).setAlignment(Text.ALIGNMENT_CENTER);
    }

    function onMouseMove(x, y) {
        # highlight the button under the mouse
        if start.contains([x, y]) then start.setColor(0.3, 0.7, 0.3);
        else start.setColor(0.2, 0.5, 0.2);
    }

    function onMouseDown(button, x, y) {
        if start.contains([x, y]) then push(Game);
    }
}
```

`shape.isHovered()` is `shape.contains(Mouse.position())`. A button that is used more than once is
best a [group](shapes.md#groups) of its rectangle and label, which `contains` treats as one shape.

## Text input

A `TextInput` is a text that the user types into.

```
from easel.shapes import TextInput;

var name = TextInput(100, 100, "", 20);   # one line, at most 20 characters
var note = TextInput(100, 150, "", null, 3);   # up to 3 lines, any length
```

The arguments are the position, the start text, the maximal length of a line and the maximal
number of lines (`null`: no limit; the default is one line), and the color.

**Focus**: the input that is focused gets the keys. The first input of a scene is focused when it
is created; `focus()` focuses another one, `isFocused()` tells, and the scene's `getFocused()` is
the focused input (or `null`).

```
function onKeyDown(key) {
    if key == "Tab" then {
        if name.isFocused() then note.focus(); else name.focus();
    }
    if key == "Enter" and name.isFocused() then Store.store("name", name.getInput());
}
```

The focused input gets each key before `onKeyDown` of the scene, which gets it too:

- A character is typed (if the line and the number of lines allow it).
- `"Backspace"` removes the last character, `"Enter"` starts a new line (if the input has more
  than one).
- Keys pressed with Control, Alt or Meta are not typed, so they work as shortcuts.
- Other keys (arrows, Escape, ...) are not typed.

Shortcuts with a plain letter (`"p"` for pause) also type into a focused input; scenes with an
input use keys that are not typed, such as Escape or the function keys, or Control.

| Function | Does |
|---|---|
| `getInput()` | the text, its lines separated by `"\n"` |
| `setInput(text)` | replaces the text |
| `setMasked(true)` | shows a star for every character, as for a password |
| `isMasked()` | whether it shows stars |
| `focus()`, `isFocused()` | see above |

A `TextInput` is a [`Text`](shapes.md#text), so it has its functions as well (`setSize`,
`setFont`, `setColor`, ...). `getText()` is the text as shown (stars, if it is masked).
