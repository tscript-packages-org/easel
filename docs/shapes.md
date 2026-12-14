# Shapes

```
from easel.shapes import Circle, Rectangle, Text, Polygon, Image, Group, TextInput;
```

A shape that is created while a scene runs belongs to that scene, which draws it on every frame
until it is removed (see [shapes of a scene](scenes.md#shapes-of-a-scene)). Coordinates are pixels
of the canvas, with (0, 0) at the top left; y grows downwards.

- [Colors](#colors)
- [All shapes](#all-shapes)
- [Circle](#circle)
- [Rectangle](#rectangle)
- [Text](#text)
- [Polygon](#polygon)
- [Image](#image)
- [Groups](#groups)
- [Collisions](#collisions)
- [Drawing with canvas](#drawing-with-canvas)
- [Custom shapes](#custom-shapes)

## Colors

Colors are red, green and blue from 0 to 1, as for `canvas`: `(1, 0, 0)` is red, `(1, 1, 1)`
white, `(0.5, 0.5, 0.5)` gray. The constructors of the shapes take the color as their last
arguments (black by default); `setColor(r, g, b, alpha=1)` changes it, where alpha is the
transparency of the color. `setOpacity` makes the whole shape transparent:

```
var glass = Rectangle(100, 100, 50, 50, 0.6, 0.8, 1);
glass.setOpacity(0.5);   # 0: invisible, 1: opaque
```

## All shapes

| Function | Does |
|---|---|
| `move(dx, dy)` | moves the shape by (dx, dy) |
| `setPosition(x, y)`, `setX(x)`, `setY(y)` | moves the shape to a position |
| `getPosition()`, `getX()`, `getY()` | the position |
| `setColor(r, g, b, alpha=1)`, `getColor()` | the color `[r, g, b, alpha]` |
| `setOpacity(value)`, `getOpacity()` | the opacity, from 0 (invisible) to 1 |
| `setHidden(hidden)`, `isHidden()` | hides the shape (`true`) or shows it again |
| `getBounds()` | the rectangle `[x, y, width, height]` around the shape, or `null` (a `Text`) |
| `getParent()` | the [group](#groups) the shape is in, or `null` |
| `getWorldPosition()`, `getWorldBounds()` | the position and the bounds on the canvas, also in a group |
| `contains([x, y])` | whether the point is in the shape |
| `isHovered()` | whether the mouse is over the shape |
| `collides(other)` | whether the shapes overlap (see [collisions](#collisions)) |

The position is the top left corner of rectangles, images and texts, and the center of circles.
In a [group](#groups) it is relative to the group.

## Circle

```
var ball = Circle(x, y, radius, r=0, g=0, b=0);
```

A circle around (x, y). `getRadius()`, `setRadius(radius)`.

## Rectangle

```
var wall = Rectangle(x, y, width, height, r=0, g=0, b=0);
```

A rectangle with its top left corner at (x, y). `getSize()` (`[width, height]`), `getWidth()`,
`getHeight()`, `setSize(width, height)`.

## Text

```
var title = Text(x, y, text, r=0, g=0, b=0);
```

A text whose top left corner is at (x, y) (with the default alignment). Anything is turned into a
String: `Text(10, 20, 42)`.

| Function | Does |
|---|---|
| `setText(text)`, `getText()`, `length()` | the text |
| `setSize(size)`, `getSize()` | the font size (16 by default) |
| `setFont(font)`, `getFont()` | the font, e.g. `"Helvetica"` (default) or `"Courier"` |
| `setAlignment(alignment)`, `getAlignment()` | where the position is: `Text.ALIGNMENT_LEFT` (the start, default), `Text.ALIGNMENT_CENTER`, `Text.ALIGNMENT_RIGHT` (the end) |

The size of a text on the canvas is not known, so a text has no bounds: it does not collide and
contains no point. To make a text clickable, put it on a rectangle and test the rectangle (see
[buttons](input.md#buttons)).

[`TextInput`](input.md#text-input) is a text that the user types into.

## Polygon

```
var spike = Polygon(100, 300, 0.5, 0.5, 0.5);   # the first corner
spike.add(30, 0);                               # the other corners, relative to the first
spike.add(15, -40);
```

A filled polygon. Its first corner is at (x, y), the **alignment point**; `add(dx, dy)` adds a
corner relative to it. Moving the polygon moves all corners.

| Function | Result |
|---|---|
| `getCorners()` | the corners on the canvas, `[[x, y], ...]` |
| `getAlignmentPoint()` | the first corner `[x, y]`; `setPosition` moves it there |
| `getPosition()` | the top left corner of the bounds (not the alignment point) |
| `getSize()` | the size of the bounds |

## Image

```
var logo = Image(x, y, source, height=null);
```

An image with its top left corner at (x, y). The source is a data URI
(`"data:image/png;base64,..."`), as for `canvas.Bitmap`; the image is scaled to the height (its own
size if `null`).

`setSource(source)` shows another image, `setHeight(height)` scales it; `getSource()`, `getSize()`,
`getWidth()`, `getHeight()`.

## Groups

A `Group(x, y)` holds shapes and moves, hides and fades them together. The positions of its
shapes are relative to the position of the group, so `Rectangle(0, 0, ...)` in a group at
(100, 100) is drawn at (100, 100) on the canvas:

```
var panel = Group(100, 100);
panel.add(Rectangle(0, 0, 200, 120, 0.9, 0.9, 0.9));
panel.add(Text(10, 10, "Score"));
var score = panel.add(Text(10, 40, "0"));   # add returns the shape

panel.move(5, 0);          # moves all three
panel.setHidden(true);     # hides all three
panel.setOpacity(0.5);     # fades all three
```

`add` takes the shape out of the scene (or out of the group it was in); `remove(shape)` and
`clear()` take shapes out of the group, after which they are no longer drawn. A group can hold
groups. `getShapes()` gives its shapes in drawing order; `getBounds()` is the rectangle around
them, and `getSize()` its size.

A subclass of `Group` is a reusable component:

```
class Button : Group {
    public:
    constructor(x, y, label) : super(x, y) {
        add(Rectangle(0, 0, 200, 50, 0.2, 0.5, 0.2));
        add(Text(100, 15, label, 1, 1, 1)).setAlignment(Text.ALIGNMENT_CENTER);
    }
}

var start = Button(300, 200, "start");
var quit = Button(300, 270, "quit");
```

A click on any of its shapes is a click on the group: `start.contains([x, y])` (see
[buttons](input.md#buttons)). Collisions use the positions on the canvas, so a shape in a group
collides with shapes outside of it, and a group collides with what one of its shapes collides with.
`getWorldPosition()` and `getWorldBounds()` give the position and the bounds of a shape on the
canvas, also when it is in a group.

A group does not clip its shapes (a shape that sticks out of it is drawn whole), and it can not be
rotated. Its shapes get no keys or clicks of their own; a [text input](input.md#text-input) in a
group still gets the keys while it is focused.

## Collisions

`a.collides(b)` is exact for two circles and for a circle and a rectangle; other shapes are
compared by their bounds (the rectangle around them), which is exact for rectangles and images and
approximate for polygons. A text collides with nothing.

```
function onUpdate() {
    for var wall in walls do {
        if player.collides(wall) then player.move(-dx, -dy);   # step back
    }
}
```

`contains([x, y])` is exact for circles and uses the bounds for the other shapes. Both use the
positions on the canvas, also for shapes in [groups](#groups).

## Drawing with canvas

`onDraw()` of a scene runs on every frame after its shapes are drawn, so it can draw over them with
`canvas` directly: effects, lines, many small things that would be too many shapes.

```
class Stars : Scene {
    public:
    constructor() : super([0, 0, 0.1]) {}

    function onDraw() {
        canvas.setFillColor(1, 1, 0.8);
        for var i in 0:100 do canvas.fillCircle((i * 73) % getWidth(), (i * 151) % getHeight(), 1);
    }
}
```

A scene may also have no shapes at all and draw everything in `onDraw`. The background is cleared
before every frame.

## Custom shapes

A subclass of `Shape` draws itself in `draw()`, with the fields `pos` (`[x, y]`), `rgb`
(`[r, g, b, alpha]`) and `opacity` of `Shape`, and gives its bounds for collisions in
`getBounds()`; both use its position `pos`, which is relative to its group if it is in one (the
group moves the canvas while its shapes draw):

```
from easel.shapes import Shape;

class Cross : Shape {
    private:
    var size;

    public:
    constructor(x, y, size_, r=0, g=0, b=0) : super(x, y, r, g, b) {
        size = size_;
    }

    function draw() {
        canvas.setFillColor(rgb[0], rgb[1], rgb[2], rgb[3]);
        canvas.setOpacity(opacity);
        canvas.fillRect(pos[0] - size, pos[1] - 2, 2 * size, 4);
        canvas.fillRect(pos[0] - 2, pos[1] - size, 4, 2 * size);
    }

    function getBounds() {
        return [pos[0] - size, pos[1] - size, 2 * size, 2 * size];
    }
}
```

The scene calls `draw()` on every frame while the shape is not hidden. `contains` uses the bounds;
for an exact test override `containsLocal([x, y])`, which gets the point in the coordinates of
`pos`:

```
    function containsLocal(point) {
        var dx = math.abs(point[0] - pos[0]);
        var dy = math.abs(point[1] - pos[1]);
        return (dx <= size and dy <= 2) or (dx <= 2 and dy <= size);
    }
```
