# Scenes

An easel app is a **stack of scenes**. The scene on top runs: easel calls its `onUpdate` and draws
its shapes on every frame, and gives it the input events. The scenes below it are paused.

```
from easel import Scene, run, push;

class Menu : Scene { ... }
class Game : Scene { ... }

run(Menu);   # Menu runs; push(Game) in Menu puts Game on top of it
```

- [The life of a scene](#the-life-of-a-scene)
- [Starting and closing scenes](#starting-and-closing-scenes)
- [Passing data](#passing-data)
- [The background and the size of the canvas](#the-background-and-the-size-of-the-canvas)
- [Shapes of a scene](#shapes-of-a-scene)
- [Sharing values: Store](#sharing-values-store)
- [Custom event loops: EventLoop](#custom-event-loops-eventloop)

## The life of a scene

A scene is a subclass of `Scene` that overrides the functions it needs. Easel calls them:

| Function | Called |
|---|---|
| `onCreate()` | once, when the scene starts: create its shapes here |
| `onUpdate()` | on every frame (about 50 per second), before the shapes are drawn |
| `onDraw()` | on every frame, after the shapes are drawn (see [drawing with canvas](shapes.md#drawing-with-canvas)) |
| `onPause()` | when the scene started another scene with `push` |
| `onResume()` | when that scene closed, and this one continues |
| `onClose()` | when the scene closed |

The input hooks (`onKeyDown`, `onMouseDown`, ...) are described in [Input](input.md).

```
class Game : Scene {
    private:
    var frames = 0;

    public:
    function onCreate() { print("start"); }
    function onUpdate() { frames += 1; }
    function onPause()  { print("paused after " + frames + " frames"); }
    function onResume() { print("back"); }
    function onClose()  { print("end"); }
}
```

Variables of the scene keep their values while it is paused: a game that pushes a pause screen
continues where it stopped.

The constructor of a scene runs when the scene is pushed, before `onCreate`. Create shapes in
`onCreate`, not in the constructor: only while the scene runs are new shapes added to it.

## Starting and closing scenes

| Function | Does |
|---|---|
| `run(SceneClass)` | starts the app with a scene; returns when the last scene closed. Called once, at the start of the program. |
| `push(SceneClass, data=null)` | starts a scene on top of the running one, which is paused |
| `close()` | (in a scene) closes it: the scene below continues, or the app ends |
| `quit(callback=null)` | closes all scenes, which ends the app; then calls the callback |

`run` and `push` take the **class** of the scene (`push(Pause)`, not `push(Pause())`); easel creates
the scene. Any subclass of `Scene` works, also a subclass of a subclass.

`push` and `close` take effect after the current function: the frame of the scene ends, and the
new scene (or the one below) runs from the next frame on. Code after `push(...)` still runs:

```
function onKeyDown(key) {
    if key == "p" then {
        push(Pause);
        print("pause pushed");   # runs; Pause starts after this function
    }
}
```

A scene that closes gets `onClose`; the scene below gets `onResume`. `quit` calls `onClose` on all
scenes, from the top, before its callback:

```
function onKeyDown(key) {
    if key == "q" then quit(function() { print("bye"); });
}
```

## Passing data

`push` takes the data for the new scene as its second argument; the scene reads it with
`getData()`:

```
class Level : Scene {
    public:
    function onCreate() {
        Text(20, 30, "level " + getData());
    }
}

push(Level, 3);
```

Scenes give results back through [`Store`](#sharing-values-store): the closing scene stores a
value, and the scene below reads it in `onResume`.

## The background and the size of the canvas

The background color is the argument of the constructor of `Scene` (red, green and blue from 0
to 1, white by default), and `setBackground` changes it:

```
class Night : Scene {
    public:
    constructor() : super([0.05, 0.05, 0.2]) {}

    function onKeyDown(key) {
        if key == "d" then setBackground(0.6, 0.8, 1);   # day
    }
}
```

`getWidth()`, `getHeight()` and `getSize()` (`[width, height]`) are the size of the canvas;
`onResize(width, height)` is called when it changes.

## Shapes of a scene

A shape that is created while a scene runs (in `onCreate`, `onUpdate`, an input hook, ...) is added
to that scene, and the scene draws it on every frame, in the order they were created: later shapes
are drawn over earlier ones.

| Function | Does |
|---|---|
| `remove(shape)` | removes the shape: it is no longer drawn |
| `clear()` | removes all shapes |
| `add(shape)` | adds a removed shape again (at the end: it is drawn last) |
| `getShapes()` | the shapes, in drawing order (a copy) |

To hide a shape for a while, `shape.setHidden(true)` is simpler than removing it.

## Sharing values: Store

`Store` keeps values by name for all scenes: settings, scores, the result of a dialog.

```
from easel import Store;

Store.store("highscore", 120);
print(Store.load("highscore", 0));   # 120; 0 if nothing is stored
print(Store.has("name"));            # false
Store.remove("highscore");
```

The keys are Strings. The values stay while the program runs; they are not saved to disk.

## Custom event loops: EventLoop

An `EventLoop` is pushed like a scene but has no shapes: it calls functions for the timer and the
canvas events, and the program draws with `canvas` itself. It runs until `close()`.

```
from easel import EventLoop, push;

var loop = EventLoop();
loop.addTimer(function(event) {
    canvas.setFillColor(0, 0, 0);
    canvas.clear();
    canvas.setFillColor(1, 1, 1);
    canvas.text(100, 100, "press a key");
});
loop.addKeyPressedListener(function[loop](event) { loop.close(); });
push(loop);
```

A scene that overrides [`onDraw`](shapes.md#drawing-with-canvas) and the [input hooks](input.md)
does the same and is usually simpler. `EventLoop` is there for code that is written for the
events of `canvas`, whose listeners get the event objects of `canvas` (`event.key`, `event.x`,
...).
