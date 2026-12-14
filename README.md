# easel

A high-level game and app framework for the Tscript canvas: activities, shapes and input.

## Install

In your project's `tscript.toml`:

```toml
[dependencies]
easel = "0.1"
```

then run `tscript install`.

## Example

```
from easel import Activity, Circle, Text, Keyboard;

class Game : Activity {
    private:
    var ball;

    public:
    function onCreate() {
        Text(20, 30, "move with a and d, quit with Escape");
        ball = Circle(100, 100, 20, 0.9, 0.2, 0.2);
    }

    function onLogic() {
        if Keyboard.keyPressed("a") then ball.move(-5, 0);
        if Keyboard.keyPressed("d") then ball.move(5, 0);
        if Keyboard.keyPressed("Escape") then finish();
    }
}

Activity.startMainActivity(Game);
```

A larger example, a platformer with a pause menu, is in [examples/platformer](examples/platformer):
run `tscript run` in that folder.

## Concepts

- **Activity**: a screen. Override `onCreate` (create the shapes), `onLogic` (called on every
  frame), `onPause`, `onResume` and `onClose`. `finish()` returns to the activity below,
  `finishAffinity(callback)` ends the app.
- **Intent**: starts another activity on top of the running one, optionally with data:
  `var i = Intent(Settings); i.putExtra(data); i.start();`. The new activity reads it with
  `getExtra()`. An intent for an `EventManager` runs a custom event loop instead.
- **Shapes**: `Circle`, `Rectangle`, `Text`, `Polygon`, `ImageView` and `EditText` (text input).
  A shape created while an activity runs is drawn by it on every frame, until
  `remove(shape)` or `clear()`. Shapes move (`move`, `moveTo`), hide (`setHidden`), fade
  (`setOpacity`) and collide (`intersects`, `intersectsPoint`, `intersectsCursor`).
- **Input**: `Keyboard.keyPressed(key)`, `Keyboard.keyReleased(key)`, `Cursor.clicked(button)`,
  `Cursor.pos()`.
- **SharedMemory**: values shared between activities: `SharedMemory.store("score", 3)`,
  `SharedMemory.load("score", 0)`.

Colors are red, green and blue from 0 to 1, as for `canvas`. Every class and function has a doc
comment in [src/easel/\_\_init\_\_.tscript](src/easel/__init__.tscript).

## Coming from gamelib.tscript

easel started as `gamelib.tscript` from the Tscript example project. Changes:

- import it with `from easel import ...;` instead of `include "gamelib.tscript";`
- no `super.init(this)` in the constructor of an activity
- colors from 0 to 1 instead of 0 to 255
- `Intent.start()` returns at once; the new activity runs from the next frame on
- `Intent` accepts any subclass of `Activity`, not only direct ones
- `Polygon` corners are relative to its first corner, so `move` moves the whole polygon
- `Text.setAlignment` works, `ImageView.setSource` keeps the new image
- rectangles that contain one another intersect
- the callback of `finishAffinity` runs once

## License

MIT
