# Getting started

This page builds a small game step by step: a ball that the player moves, coins to collect, and a
pause screen.

## Setting up the project

Create a project and add easel to it:

```shell
tscript init
```

In the `tscript.toml` of the new project:

```toml
[dependencies]
easel = "0.1"
```

Then `tscript install` downloads easel into the project. The code below goes into
`src/main.tscript`; `tscript run` runs it.

## A first scene

A **scene** is a screen of the app: a subclass of `Scene`. `run` starts the first scene and
returns when the app ends.

```
from easel import Scene, run;
from easel.shapes import Circle;

class Game : Scene {
    public:
    function onCreate() {
        Circle(100, 100, 20, 0.9, 0.2, 0.2);
    }
}

run(Game);
```

`onCreate` runs once, when the scene starts. A shape that is created while a scene runs belongs to
that scene: easel draws it on every frame, so the circle stays on the canvas without further code.
The numbers are the center (100, 100), the radius 20 and the color: red, green and blue from 0
to 1.

## Moving

`onUpdate` runs on every frame (about 50 times a second), before the shapes are drawn. Keep the
circle in a variable of the scene and move it while a key is held:

```
from easel import Scene, run;
from easel.shapes import Circle;
from easel.input import Keyboard;

class Game : Scene {
    private:
    var player;

    public:
    function onCreate() {
        player = Circle(100, 100, 20, 0.9, 0.2, 0.2);
    }

    function onUpdate() {
        if Keyboard.isDown("ArrowLeft") then player.move(-4, 0);
        if Keyboard.isDown("ArrowRight") then player.move(4, 0);
        if Keyboard.isDown("ArrowUp") then player.move(0, -4);
        if Keyboard.isDown("ArrowDown") then player.move(0, 4);
    }
}

run(Game);
```

`Keyboard.isDown` *polls*: it says whether a key is held at this moment. That suits movement,
which lasts as long as the key is held.

## Collecting coins

Shapes know whether they overlap: `collides`. A collected coin is removed from the scene, so it is
no longer drawn. A `Text` shows the score.

```
from easel import Scene, run;
from easel.shapes import Circle, Text;
from easel.input import Keyboard;

class Game : Scene {
    private:
    var player;
    var coins = [];
    var score = 0;
    var scoreText;

    public:
    function onCreate() {
        scoreText = Text(20, 30, "score: 0");
        for var i in 0:5 do coins.push(Circle(150 + 100 * i, 300, 10, 1, 0.8, 0));
        player = Circle(100, 100, 20, 0.9, 0.2, 0.2);
    }

    function onUpdate() {
        if Keyboard.isDown("ArrowLeft") then player.move(-4, 0);
        if Keyboard.isDown("ArrowRight") then player.move(4, 0);
        if Keyboard.isDown("ArrowUp") then player.move(0, -4);
        if Keyboard.isDown("ArrowDown") then player.move(0, 4);

        for var i in 0:coins.size() do {
            if player.collides(coins[i]) then {
                remove(coins[i]);   # the scene no longer draws it
                coins.remove(i);
                score += 1;
                scoreText.setText("score: " + score);
                break;              # the indices changed
            }
        }
    }
}

run(Game);
```

## A pause screen

Pressing a key is a single event, not a state that lasts. Scenes get such events in **input
hooks**: `onKeyDown(key)` runs once per key press. `push` starts another scene on top of the
running one, which pauses until the new one closes:

```
from easel import Scene, run, push;
from easel.shapes import Text;

class Pause : Scene {
    public:
    constructor() : super([0.2, 0.2, 0.3]) {}   # the background color

    function onCreate() {
        Text(100, 100, "paused: press p to continue", 1, 1, 1);
    }

    function onKeyDown(key) {
        if key == "p" then close();
    }
}

class Game : Scene {
    public:
    function onKeyDown(key) {
        if key == "p" then push(Pause);
        if key == "Escape" then close();
    }
}

run(Game);
```

`close()` ends a scene: the scene below continues (and gets `onResume`), and when the last scene
closes, `run` returns and the program ends.

## Next

- [Scenes](scenes.md): the life of a scene, passing data between scenes, `Store`
- [Input](input.md): all input hooks, `Mouse`, text input
- [Shapes](shapes.md): all shapes, colors, collisions, drawing with `canvas`
- the [platformer example](../examples/platformer)
