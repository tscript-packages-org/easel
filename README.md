# easel

A high-level game and app framework for the Tscript canvas: scenes, shapes and input.

## Install

In your project's `tscript.toml`:

```toml
[dependencies]
easel = "0.1"
```

then run `tscript install`.

## Example

```
from easel import Scene, run;
from easel.shapes import Circle, Text;
from easel.input import Keyboard;

class Game : Scene {
    private:
    var ball;

    public:
    function onCreate() {
        Text(20, 30, "move with a and d, quit with Escape");
        ball = Circle(100, 100, 20, 0.9, 0.2, 0.2);
    }

    function onUpdate() {
        if Keyboard.isDown("a") then ball.move(-5, 0);
        if Keyboard.isDown("d") then ball.move(5, 0);
        if Keyboard.isDown("Escape") then close();
    }
}

run(Game);
```

A larger example, a platformer with a pause menu, is in [examples/platformer](examples/platformer):
run `tscript run` in that folder.

## Modules

### easel: scenes

- `run(Game)` starts the app with a scene class and returns when all scenes are closed.
- **Scene**: a screen. Override `onCreate` (create the shapes), `onUpdate` (called on every frame),
  `onPause`, `onResume` and `onClose`. `close()` returns to the scene below.
- `push(Settings, data)` starts another scene on top of the running one; it reads the data with
  `getData()`. `quit(callback)` closes all scenes.
- **EventLoop**: a custom event loop with listeners for the timer and the canvas events, started
  with `push(loop)` and ended with `loop.close()`.
- **Store**: values shared between scenes: `Store.store("score", 3)`, `Store.load("score", 0)`.

### easel.shapes: what scenes draw

`Circle`, `Rectangle`, `Text`, `Polygon`, `Image` and `TextInput` (text input; `setMasked(true)`
for passwords). A shape created while a scene runs is drawn by it on every frame, until
`remove(shape)` or `clear()`. Shapes move (`move`, `setPosition`, `setX`, `setY`), hide
(`setHidden`), fade (`setOpacity`) and collide (`collides`, `contains(point)`, `isHovered()`).

### easel.input: keyboard and mouse

`Keyboard.isDown(key)`, `Keyboard.wasReleased(key)`, `Mouse.isDown(button)`, `Mouse.position()`,
`Mouse.x()`, `Mouse.y()`.

Colors are red, green and blue from 0 to 1, as for `canvas`. Every class and function has a doc
comment in [src/easel](src/easel).

## Coming from gamelib.tscript

easel started as `gamelib.tscript` from the Tscript example project. Changes:

- three modules instead of `include "gamelib.tscript";`: `easel`, `easel.shapes`, `easel.input`
- renamed:

  | gamelib | easel |
  |---|---|
  | `Activity` | `Scene` |
  | `Activity.startMainActivity(Game)` | `run(Game)` |
  | `Intent(Pause).start()`, `putExtra(data)` | `push(Pause, data)` |
  | `getExtra()` | `getData()` |
  | `finish()` | `close()` |
  | `finishAffinity(callback)` | `quit(callback)` |
  | `onLogic` | `onUpdate` |
  | `EventManager` | `EventLoop` |
  | `SharedMemory` | `Store` |
  | `Keyboard.keyPressed`, `keyReleased` | `Keyboard.isDown`, `wasReleased` |
  | `Cursor.clicked`, `pos`, `posX`, `posY` | `Mouse.isDown`, `position`, `x`, `y` |
  | `Cursor.moving`, `movingOutside` | `Mouse.isMoving`, `hasLeft` |
  | `getPositionX`, `getPositionY` | `getX`, `getY` |
  | `moveTo`, `moveToX`, `moveToY` | `setPosition`, `setX`, `setY` |
  | `intersects`, `intersectsPoint`, `intersectsCursor` | `collides`, `contains`, `isHovered` |
  | `ImageView` | `Image` |
  | `EditText`, `setInputType(EditText.PASSWORD)`, `detectNextInput` | `TextInput`, `setMasked(true)`, `update` |

- no `super.init(this)` in the constructor of a scene
- colors from 0 to 1 instead of 0 to 255
- `push` returns at once; the new scene runs from the next frame on
- `push` accepts any subclass of `Scene`, not only direct ones
- `Polygon` corners are relative to its first corner, so `move` moves the whole polygon
- `Text.setAlignment` works, `Image.setSource` keeps the new image
- rectangles that contain one another collide
- the callback of `quit` runs once
- a key or click no longer carries over to the next scene

## License

MIT
