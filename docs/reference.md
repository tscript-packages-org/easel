# API reference

All classes and functions of easel, by module. Colors are red, green and blue (and alpha) from 0
to 1. The guides explain them in context: [scenes](scenes.md), [input](input.md),
[shapes](shapes.md).

- [easel](#easel): [`run`, `push`, `quit`](#functions), [`Scene`](#scene), [`Store`](#store), [`EventLoop`](#eventloop)
- [easel.input](#easelinput): [`Keyboard`](#keyboard), [`Mouse`](#mouse)
- [easel.shapes](#easelshapes): [`Shape`](#shape), [`Circle`](#circle), [`Rectangle`](#rectangle), [`Text`](#text), [`Polygon`](#polygon), [`Image`](#image), [`TextInput`](#textinput)

Functions and classes whose names start with `internal`, and the modules `easel.runtime`,
`easel.app`, `easel.scene`, `easel.eventloop` and `easel.store`, are used by easel itself.

## easel

```
from easel import Scene, run, push, quit, Store, EventLoop;
```

### Functions

| Function | Description |
|---|---|
| `run(sceneClass)` | Runs the app: starts the scene class and returns when all scenes are closed. Called once. |
| `push(target, data=null)` | Starts a scene (a subclass of `Scene`) or an `EventLoop` on top of the running scene, which is paused until the new one closes. The scene reads the data with `getData()`. Takes effect after the current function. |
| `quit(callback=null)` | Closes all scenes (each gets `onClose`), which ends the app; then calls the callback. |

`run` and `push` throw an error for anything but a subclass of `Scene` or an `EventLoop`; `push`
throws one if no app runs.

### Scene

`class Scene`, the screens of the app. `constructor(background=[1, 1, 1])` (protected): the
background color `[r, g, b]`.

**Overridable** (they do nothing by default):

| Function | Called |
|---|---|
| `onCreate()` | once, when the scene starts |
| `onUpdate()` | on every frame, before the shapes are drawn |
| `onDraw()` | on every frame, after the shapes are drawn |
| `onPause()` | when the scene pushed another one |
| `onResume()` | when that one closed |
| `onClose()` | when the scene closed |
| `onKeyDown(key)` | when a key is pressed, and again while it is held ([key names](input.md#key-names)) |
| `onKeyUp(key)` | when a key is released |
| `onMouseDown(button, x, y)` | when a mouse button (`"left"`, `"middle"`, `"right"`) is pressed |
| `onMouseUp(button, x, y)` | when a mouse button is released |
| `onMouseMove(x, y)` | when the mouse moves |
| `onResize(width, height)` | when the canvas changes its size |

**Public**:

| Function | Description |
|---|---|
| `add(shape)` | Adds the shape (shapes are added when they are created); it is drawn last. |
| `remove(shape)` | Removes the shape, so that it is no longer drawn. |
| `getShapes()` | The shapes in drawing order (a copy). |
| `getFocused()` | The `TextInput` that gets the keys, or `null`. |

**Protected** (for subclasses):

| Function | Description |
|---|---|
| `close()` | Closes the scene: the scene below continues, or the app ends. |
| `getData()` | The data of `push`, or `null`. |
| `setBackground(r, g, b)` | Sets the background color. |
| `getSize()`, `getWidth()`, `getHeight()` | The size of the canvas. |
| `clear()` | Removes all shapes. |

### Store

`class Store`, values that scenes share, by name (static functions).

| Function | Description |
|---|---|
| `Store.store(key, value)` | Stores the value under the key (a String). |
| `Store.load(key, default=null)` | The value stored under the key, or the default. |
| `Store.has(key)` | Whether a value is stored under the key. |
| `Store.remove(key)` | Removes the value stored under the key. |

### EventLoop

`class EventLoop`, a custom event loop without shapes, started with `push(loop)`. The listeners get
the event objects of `canvas`.

| Function | Description |
|---|---|
| `addTimer(listener)` | Calls the function on every frame. |
| `addKeyPressedListener(listener)`, `addKeyReleasedListener(listener)` | Key events (`event.key`). |
| `addMousePressedListener(listener)`, `addMouseReleasedListener(listener)` | Mouse button events (`event.button`, `event.x`, `event.y`). |
| `addMouseMoveListener(listener)`, `addMouseOutListener(listener)` | Mouse movement. |
| `addResizeListener(listener)` | Resizing (`event.width`, `event.height`). |
| `getListeners()` | The listeners by event name. |
| `close()` | Ends the loop: the scene below continues. |

## easel.input

```
from easel.input import Keyboard, Mouse;
```

Both forget the held keys and buttons when the scene on top changes.

### Keyboard

| Function | Description |
|---|---|
| `Keyboard.isDown(key)` | Whether the key is held now. |
| `Keyboard.wasReleased(key)` | Whether the key was pressed and is up again. |

### Mouse

| Member | Description |
|---|---|
| `Mouse.LEFT`, `Mouse.RIGHT` | The buttons `"left"` and `"right"`. |
| `Mouse.isDown(button="left")` | Whether the button is held now. |
| `Mouse.position()` | The position `[x, y]`; `[-10, -10]` before the mouse moved. |
| `Mouse.x()`, `Mouse.y()` | The coordinates of the position. |
| `Mouse.isMoving()` | Whether the mouse moved recently (within the last 10 calls). |
| `Mouse.hasLeft()` | Whether the mouse left the canvas since the last call. |

## easel.shapes

```
from easel.shapes import Shape, Circle, Rectangle, Text, Polygon, Image, Group, TextInput;
```

### Shape

`class Shape`, the base of all shapes. `constructor(x, y, r=0, g=0, b=0)` (protected) adds the shape
to the running scene. Protected fields for subclasses: `pos` (`[x, y]`), `rgb` (`[r, g, b, alpha]`),
`opacity`, `hidden`.

| Function | Description |
|---|---|
| `move(dx, dy)` | Moves the shape by (dx, dy). |
| `setPosition(x, y)`, `setX(x)`, `setY(y)` | Moves the shape to the position. |
| `getPosition()`, `getX()`, `getY()` | The position (relative to its group, if it is in one). |
| `getWorldPosition()` | The position on the canvas. |
| `getParent()` | The group the shape is in, or `null`. |
| `setColor(r, g, b, alpha=1)`, `getColor()` | The color `[r, g, b, alpha]`. |
| `setOpacity(value)`, `getOpacity()` | The opacity, from 0 (invisible) to 1. |
| `setHidden(hidden)`, `isHidden()` | Hides the shape or shows it again. |
| `getBounds()` | The rectangle `[x, y, width, height]` around the shape, or `null`. Override it in custom shapes. |
| `getWorldBounds()` | The bounds on the canvas. |
| `contains(point)` | Whether the point `[x, y]` of the canvas is in the shape. |
| `containsLocal(point)` | Whether the point, in the coordinates of the position, is in the shape: by the bounds. `contains` calls it; override it in custom shapes for an exact test. |
| `isHovered()` | Whether the mouse is over the shape. |
| `collides(other)` | Whether the shapes overlap on the canvas: exact for circles and rectangles, by the bounds otherwise; a group by its shapes. |
| `draw()` | Draws the shape; the scene calls it on every frame. Override it in custom shapes. |

### Circle

`Circle(x, y, radius, r=0, g=0, b=0)`: a circle around (x, y).

| Function | Description |
|---|---|
| `getRadius()`, `setRadius(radius)` | The radius. |

### Rectangle

`Rectangle(x, y, width, height, r=0, g=0, b=0)`: a rectangle with its top left corner at (x, y).

| Function | Description |
|---|---|
| `getSize()`, `getWidth()`, `getHeight()` | The size. |
| `setSize(width, height)` | Sets the size. |

### Text

`Text(x, y, text, r=0, g=0, b=0)`: a text at (x, y). It has no bounds.

| Member | Description |
|---|---|
| `Text.ALIGNMENT_LEFT`, `Text.ALIGNMENT_CENTER`, `Text.ALIGNMENT_RIGHT` | The alignments: the text starts, is centered or ends at its position. |
| `getText()`, `setText(text)` | The text (anything is turned into a String). |
| `length()` | The number of characters. |
| `getSize()`, `setSize(size)` | The font size (16). |
| `getFont()`, `setFont(font)` | The font (`"Helvetica"`). |
| `getAlignment()`, `setAlignment(alignment)` | The alignment (`"left"`). |

### Polygon

`Polygon(x, y, r=0, g=0, b=0)`: a polygon with its first corner, the alignment point, at (x, y).

| Function | Description |
|---|---|
| `add(dx, dy)` | Adds a corner at (dx, dy) from the alignment point. |
| `getCorners()` | The corners on the canvas, `[[x, y], ...]`. |
| `getAlignmentPoint()` | The first corner. `setPosition` moves it. |
| `getPosition()`, `getSize()` | The top left corner and the size of the bounds. |

### Image

`Image(x, y, source, height=null)`: an image (a data URI, as for `canvas.Bitmap`) with its top left
corner at (x, y), scaled to the height (its own if `null`).

| Function | Description |
|---|---|
| `getSource()`, `setSource(source)` | The image. |
| `setHeight(height)` | Scales the image to the height. |
| `getSize()`, `getWidth()`, `getHeight()` | The size. |

### Group

`Group(x, y)`: an empty group at (x, y), which moves, hides and fades its shapes together. Their
positions are relative to the group's. It does not clip or rotate them.

| Function | Description |
|---|---|
| `add(shape)` | Adds the shape (drawn last) and returns it; it leaves its scene or group. Throws if the shape is the group or contains it. |
| `remove(shape)` | Removes the shape from the group. |
| `clear()` | Removes all shapes. |
| `getShapes()` | The shapes in drawing order (a copy). |
| `getBounds()`, `getSize()` | The rectangle around the bounds of its shapes (`null` if none has bounds) and its size (`[0, 0]` then). |

### TextInput

`TextInput(x, y, text="", maxLineLength=null, maxLines=1, r=0, g=0, b=0)`: a `Text` that the user
types into while it is focused; `null` means no limit. The first input of a scene is focused when
it is created.

| Function | Description |
|---|---|
| `getInput()`, `setInput(text)` | The text, its lines separated by `"\n"`. |
| `setMasked(masked)`, `isMasked()` | Shows a star for every character (`true`). |
| `focus()` | Makes it the input of its scene that gets the keys. |
| `isFocused()` | Whether it gets the keys. |
