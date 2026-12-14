# easel

A high-level game and app framework for the Tscript canvas: scenes, shapes and input.

Instead of drawing every frame by hand with `canvas`, an easel app is made of **scenes** (the
screens of the app). A scene creates **shapes** once, and easel draws them on every frame; the
scene moves them, reacts to keys and clicks, and starts other scenes.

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
    }

    function onKeyDown(key) {
        if key == "Escape" then close();
    }
}

run(Game);
```

## Install

In the `tscript.toml` of your project:

```toml
[dependencies]
easel = "0.1"
```

Then run `tscript install` (see [packages](https://github.com/Leko1705/Tscript/blob/main/hotwo/packages.md)).

## Documentation

| Page | Contents |
|---|---|
| [Getting started](docs/getting_started.md) | A first game, step by step |
| [Scenes](docs/scenes.md) | The life of a scene, switching scenes, passing data, `Store` |
| [Input](docs/input.md) | Input hooks, polling with `Keyboard` and `Mouse`, `TextInput` |
| [Shapes](docs/shapes.md) | Circles, rectangles, texts, polygons, images, collisions, drawing with `canvas` |
| [API reference](docs/reference.md) | Every class and function |
| [Migrating from gamelib](docs/migrating_from_gamelib.md) | For code written for `gamelib.tscript` |

Every class and function also has a doc comment (`#* ... *#`) in [src/easel](src/easel), which the
IntelliJ plugin shows in its quick documentation.

## Examples

[examples/platformer](examples/platformer): a platformer with levels, a pause menu, a stats screen
with a text input, and a scene that draws with `canvas`. Run `tscript run` in that folder.

## Modules

| Module | Contents |
|---|---|
| `easel` | `Scene`, `run`, `push`, `quit`, `Store`, `EventLoop` |
| `easel.shapes` | `Shape`, `Circle`, `Rectangle`, `Text`, `Polygon`, `Image`, `TextInput` |
| `easel.input` | `Keyboard`, `Mouse` |

## License

MIT, see [LICENSE](LICENSE).
