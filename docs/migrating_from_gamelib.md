# Migrating from gamelib

easel started as `gamelib.tscript` of the Tscript example project. This page lists what changed for
code written for gamelib.

## Importing

Instead of `include "gamelib.tscript";`, add easel to `tscript.toml` (see the
[README](../README.md#install)) and import from its three modules:

```
from easel import Scene, Store, run, push, quit;
from easel.shapes import Circle, Rectangle, Text, Polygon, Image, TextInput;
from easel.input import Keyboard, Mouse;
```

## Renamed

| gamelib | easel |
|---|---|
| `Activity` | `Scene` |
| `Activity.startMainActivity(Game)` | `run(Game)` |
| `var i = Intent(Pause); i.putExtra(data); i.start();` | `push(Pause, data)` |
| `getExtra()` | `getData()` |
| `finish()` | `close()` |
| `finishAffinity(callback)` | `quit(callback)` |
| `onLogic` | `onUpdate` |
| `EventManager`, `Intent(manager).start()` | `EventLoop`, `push(loop)` |
| `SharedMemory` | `Store` |
| `Keyboard.keyPressed`, `Keyboard.keyReleased` | `Keyboard.isDown`, `Keyboard.wasReleased` |
| `Cursor` | `Mouse` |
| `Cursor.clicked`, `pos`, `posX`, `posY` | `Mouse.isDown`, `position`, `x`, `y` |
| `Cursor.moving`, `movingOutside` | `Mouse.isMoving`, `hasLeft` |
| `getPositionX`, `getPositionY` | `getX`, `getY` |
| `moveTo`, `moveToX`, `moveToY` | `setPosition`, `setX`, `setY` |
| `intersects`, `intersectsPoint`, `intersectsCursor` | `collides`, `contains`, `isHovered` |
| `ImageView` | `Image` |
| `EditText` | `TextInput` |
| `setInputType(EditText.PASSWORD)`, `setInputType(EditText.TEXT)` | `setMasked(true)`, `setMasked(false)` |

## Removed

- `super.init(this)` in the constructor of an activity: scenes need nothing in their constructor.
- `EditText.detectNextInput()` and `inputDetected()`: a `TextInput` gets the keys by itself while
  it is focused (see [text input](input.md#text-input)); react to typing in `onKeyDown`.

## Changed behavior

- **Colors** are from 0 to 1 instead of 0 to 255: `Text(..., 255, 255, 255)` becomes
  `Text(..., 1, 1, 1)`, `setBackground(160/255, 160/255, 255)` becomes `setBackground(0.63, 0.63, 1)`.
- **`push` returns at once**: `Intent.start()` ran the new activity to its end before it returned;
  `push` starts the new scene after the current function, and the scene that pushed it continues in
  `onResume`.
- `push` accepts any subclass of `Scene`, not only direct subclasses of `Activity`.
- **Polygon corners** are relative to the first corner, so `move` moves the whole polygon.
- `Text.setAlignment` works; `Image.setSource` keeps the new image.
- Rectangles that contain one another collide.
- The callback of `quit` runs once.
- A key or click no longer carries over to the next scene.

## Clicks

gamelib code checks clicks by polling, which is true on every frame while the button is held:

```
if pauseBtn.intersectsCursor() and Cursor.clicked() then { ... }
```

In easel, `onMouseDown` is called once per click:

```
function onMouseDown(button, x, y) {
    if pauseBtn.contains([x, y]) then push(Pause);
}
```

See [input](input.md) for the other hooks.
