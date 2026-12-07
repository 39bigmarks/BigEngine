# Bigs — Engine-specific Scripting Language

---

<h3 style="color:orange">Warning</h3>
Most of this is subject to change, as it's still in the designing phase. Please take it all with a grain of salt.

---

**Bigs** is BigEngine's primary text-based scripting language.<br>
It's how you have control over objects in BigEngine.<br>

In BigEngine, these are called "**Behaviors**", and are attached to objects.<br>

---

<h3 style="color:mediumseagreen">Tip</h3>
Bigs is almost completely <b>case insensitive</b>, but the elements that <i>are</i> case sensitive will be mentioned as such.

---

Every behavior file adapts to what kind of object it's attached to. For example, a Prop will have different features compared to a Light. Props don't have a built-in "strength" value, but Lights do.

Fun fact: I chose the name "Bigs" cause I thought it was funny and sounds like Skips from Regular Show.

---

<h3 style="color:mediumturquoise">Note</h3>
These docs are written assuming you have at least a little bit of knowledge about writing code. If you don't, don't worry! I try not to get too lost in the sauce.

---

One more important thing to note, there is no indentation in Bigs. It is all inline.

## Table of contents

- [Getting Started](#getting-started)
- [Hello World](#hello-world)
- [Parameters](#parameters)
- [`If` Statements](#if-statements)
<details>
    <summary><a href="#keyword-reference">Keyword Reference</a></summary>

- [`log`](#log)
    - [`logwarn`](#logwarn)
    - [`logerr`](##logerr)
- [`move`](#move)
- [`rot`](#rot)
- [`size`](#size)
- [`var`](#size)
- [`val`](#size)
- [`value`](#size)
- [`if`](#if)
- [`inline`](#inline)
- [`quit`](#quit)

</details>
<details>
  <summary><a href="#built-in-vars">Built-in Parameter Reference</a></summary>

  - [`@fps`](#fps)
  - [`@br`](#br)
  - [`@wWidth`](#wwidth)
  - [`@wHeight`](#wheight)
  - [`@wSize`](#wsize)
  - [`@wPosX`](#wposx)
  - [`@wPosY`](#wposy)
  - [`@wPos`](#wpos)
  - [`@sWidth`](#swidth)
  - [`@sHeight`](#sheight)
  - [`@sSize`](#ssize)
  - [`@mousePosX`](#mouseposx)
  - [`@mousePosY`](#mouseposy)
  - [`@mouseAbsPosX`](#mouseabsposx)
  - [`@mouseAbsPosY`](#mouseabsposy)
  - [`@mousePos`](#mousepos)
  - [`@mouseAbsPos`](#mouseabspos)
  - [`@mouseDeltaX`](#mousedeltax)
  - [`@mouseDeltaY`](#mousedeltay)
  - [`@mouseDelta`](#mousedelta)
  - [`@dt`](#dt)
  - [`@posX`](#posx)
  - [`@posY`](#posy)
  - [`@posZ`](#posz)
  - [`@sizeX`](#sizex)
  - [`@sizeY`](#sizey)
  - [`@sizeZ`](#sizez)
  - [`@pos`](#pos)
  - [`@size`](#size)
  - [`@MATH.tau`](#math.tau)
  - [`@MATH.e`](#math.e)
  - [`@MATH.pi`](#math.pi)
  - [`@\`](#esc)

</details>

---
## Getting started

Create a file in your Assets folder named `Behavior.bigs`, or `Behaviour.bigs` if you're not american. See, I'm inclusive!<br>
When you're ready to begin, open it up in the text editor of your choosing.

One good text editor is <a href="https://notepad-plus-plus.org/" target="_blank">Notepad++</a>.

Behaviors are split into **4 sections**, written as follows:

```bigs
--parameters
...

--start
...

--update
...

--end
...
```

- `parameters` is a list of settings you can add to make your behavior dynamic and expose a list of parameters to the editor.<br>
- `start` fires at the start of the program/scene.<br>
- `update` loops forever until the end of the scene.<br>
- `end` fires at the end of the program/scene.<br>

You can omit these when you don't need them, but at least one of them is required for a behavior to do anything.

---
## Hello World

A simple Hello World behavior would look like this:

```bigs
// Hello world script :)
--start
log Hello World!
```

---

<h3 style="color:mediumseagreen">Tip</h3>
<code>//</code> is the prefix for a comment, but it can only be added at the beginning of lines.<br>
They are ignored by the application, and can be used to document your code.

---

The `log` keyword is used to print messages to the console.

Finally, in the editor, attach Behavior.bigs (or Behaviour.bigs) to an object in the editor by drag and dropping the file over the object's icon in the object list. A behavior icon should then appear on the bottom right corner of the object's icon when you hover over it.

When you now run your program, `Hello World!` will appear in the console! Very exciting.

---
## Parameters
Parameters allow you to reuse and alter a value by it's label.<br>
You can think of parameters like an envelope with a written label on it, and the stuff inside is it's value.<br>

---

<h3 style="color:purple">Important</h3>
Parameters are one of the main things that are <b>case sensitive</b>. Use them with that in mind!

---

In Bigs, There are 2 main kinds of parameters:
- `$` User parameters
- `@` Built-in parameters

Any parameter requires it's prefix (`$` or `@`) when referring to their labels.

User parameters are ones you create in your own behaviors.<br>

Built-in parameters are ones provided by BigEngine, they give you access to most of the useful stuff you can't normally access.

You can view a list of every built-in parameter [here](#built-in-params).

To create a parameter, the basic structure looks like this:
```bigs
--parameters
visiblity $label =value
```

- `visiblity` can either be `hidden` or `exposed`, meaning hidden or exposed to the editor.
- `label` can be anything you want! As long as it's alphanumeric.
- `value` can also be anything you want.

A real example might be a name:

```bigs
--parameters
exposed $name =Greg

--start
log Hello, $name :)
```

Expected result:
```
Hello, Greg :)
```

To alter a parameter in code, simply:

```bigs
--update
set $label =value
```

If the value is a number, instead of using `=`, you could use any of the following:
- `+`: Add
- `-`: Subtract
- `*`: Multiply
- `/`: Divide
- `^`: Exponent

With this, a very simple coin system could look like:

```bigs
--parameters
// Create $coins and initialize it to 0.
hidden $coins =0

--update
// Add 1 to $coins.
set $coins +1
```

This at it's current state is not super useful, however.<br>
Since it's in `--update` by itself, it will simply keep adding 1 to the value of `$coins` every frame.<br>
Which is why we should move onto `if` statements!

---
## `if` Statements
An `if` statement is a way to only fire a set of actions when you want them to.<br>

The simple structure looks like this:
```bigs
if condition: action
```

And optionally, you can chain more conditions together, as well as actions, by using `&&`:
```bigs
if condition && condition: action && action && action
```

To negate a condition, simply place `!` before it:
```bigs
if !condition: action
```

For example, following the coin system, to increment coins _only_ when pressing E, you could do:

```bigs
--parameters
hidden $coins =0

--update
if keypress E: set $coins +1
```

---

<h3 style="color:purple">Important</h3>
For user input, these <code>if</code> statements always need to run in the <code>--update</code> section, so that it can always perform the comparison.

---

Let's take this apart.

```bigs
--parameters
hidden $coins =0
```
We're creating a parameter invisible to the editor labeled "coins", and initially setting it's value to 0.

```bigs
--update
if keypress E: set $coins +1
```

Then we're checking every frame if at any point you've pressed E.<br>
If you have, increment `$coins` by 1. Simple.

To put the cherry on top, let's send some text to the console when you press E, like so:

```bigs
--parameters
hidden $coins =0

--update
if keypress E: set $coins +1 && log Coin collected! ($coins)
```

Expected output, pressing E 3 times:
```
Coin collected! (1)
Coin collected! (2)
Coin collected! (3)
```

Fantastic, we have something useful!

One final thing:<br>
The order of which conditions and actions are chained matters.<br>
Notice how the output starts at 1, despite coins being initialized to 0.<br>
If the increment action and the log action were swapped, it would look like this:
```bigs
if keypress E: log Coin collected! ($coins) && set $coins +1
```

Expected output, pressing E 3 times:
```
Coin collected! (0)
Coin collected! (1)
Coin collected! (2)
```

...which is not correct. The value would still be 3 at the end, but it ends up logging the coin's value before it's incremented.

---

## Keyword Reference
A reference for every keyword you can currently use.

<a id="log"></a>
### `log`
Logs text to the console.
#### Aliases:
- `log`: Logs a message in the console.
- `logwarn`: Logs a warning in the console.
- `logerr`: Logs an error in the console.
#### Usage:
```bigs
log Hello World
logwarn Something might be happening unintentionally!
logerr We're doomed
```
#### Example output:
```
Hello World
WARN: Something might be happening unintentionally!
ERROR: We're doomed
```

<a id="move"></a>
### `move`
Moves the object attached to the behavior.
#### Aliases:
- `pos`: Moves by every axis.
- `posX`: Moves by the X axis only.
- `posY`: Moves by the Y axis only.
- `posZ`: Moves by the Z axis only.
- `posXY`: Moves by the X and Y axes.
- `posXZ`: Moves by the X and Z axes.
- `posYZ`: Moves by the Y and Z axes.
#### Usage:
- `move +1` - Adds 1 to every axis.<br>
- `move -1` - Subtracts 1 from every axis.<br>
- `moveX *3` - Multiplies the X axis by 3.<br>
- `moveYZ *5` - Multiplies Y and Z axes by 5.<br>

<a id="rot"></a>
### `rot`
Rotates the object attached to the behavior. (Euler)
#### Aliases:
- `rot`: Rotates by every axis.
- `rotX`: Rotates by the X axis only.
- `rotY`: Rotates by the Y axis only.
- `rotZ`: Rotates by the Z axis only.
- `rotXY`: Rotates by the X and Y axes.
- `rotXZ`: Rotates by the X and Z axes.
- `rotYZ`: Rotates by the Y and Z axes.
#### Usage:
- `rot +1` - Adds 1 to every axis.<br>
- `rot -1` - Subtracts 1 from every axis.<br>
- `rotX *3` - Multiplies the X axis by 3.<br>
- `rotYZ ^5` - Exponents Y and Z axes by 5.<br>

<a id="size"></a>
### `size`
Scales the object attached to the behavior.
#### Aliases:
- `size`: Scales by every axis.
- `sizeX`: Scales by the X axis only.
- `sizeY`: Scales by the Y axis only.
- `sizeZ`: Scales by the Z axis only.
- `sizeXY`: Scales by the X and Y axes.
- `sizeXZ`: Scales by the X and Z axes.
- `sizeYZ`: Scales by the Y and Z axes.

#### Usage:
- `size +1` - Adds 1 to every axis.<br>
- `size -1` - Subtracts 1 from every axis.<br>
- `sizeX *3` - Multiplies the X axis by 3.<br>
- `sizeYZ *5` - Multiplies Y and Z axes by 5.<br>

<a id="if"></a>
### `if`
Fires an action depending on a condition.
#### Usage:
`if condition: action`<br>
#### Example:
`if @posY >0: moveY -0.05`<br>

<a id="inline"></a>
### `inline`
Fires a series of actions separated by `&&`.
#### Usage:
`inline action && action && ...`<br>
#### Example:
`inline moveX +5 && log Moved 5 spaces rightwards.`

<a id="quit"></a>
### `quit`
Closes the application.
#### Usage:
`quit`<br>


---

<a id="built-in-params"></a>
## Built-in Parameter Reference
A reference for every built-in parameter you can currently use.

---
<a id="fps"></a>
### `@fps`
Current framerate.
#### Usage:
- `log FPS: @fps`
- `if @fps <60: logwarn Conductor, we have a problem.`
#### Example output:
`FPS: 60`

---
<a id="br"></a>
### `@br`
Line break.
#### Usage:
- `log This is a@brline break.`
#### Example output:
```
This is a
line break.
```

---
<a id="wwidth"></a>
### `@wWidth`
Pixel width of the program window.
#### Usage:
- `log Window width: @wWidth`
#### Example output:
`Window height: 800`

---
<a id="wheight"></a>
### `@wHeight`
Pixel height of the program window.
#### Usage:
- `log Window height: @wHeight`
#### Example output:
`Window height: 600`

---
<a id="wsize"></a>
### `@wSize`
Pixel size of the program window.
#### Usage:
- `log Window height: @wSize`
#### Example output:
`Window height: <800, 600>`

---
<a id="wposx"></a>
### `@wPosX`
Pixel X position of the program window.
#### Usage:
- `log Window X position: @wPosX`
#### Example output:
`Window X position: 560`

---
<a id="wposy"></a>
### `@wPosY`
Pixel Y position of the program window.
#### Usage:
- `log Window Y position: @wPosY`
#### Example output:
`Window X position: 216`

---
<a id="wpos"></a>
### `@wPos`
Pixel position of the program window.
#### Usage:
- `log Window position: @wPos`
#### Example output:
`Window position: <560, 216>`

---
<a id="swidth"></a>
### `@sWidth`
Pixel width of the screen.

**Info:** The screen used will be the one that the program is currently occupying.
#### Usage:
- `log Screen width: @sWidth`
#### Example output:
`Screen width: 1920`

---
<a id="sheight"></a>
### `@sHeight`
Pixel height of the screen.

**Info:** The screen used will be the one that the program is currently occupying.
#### Usage:
- `log Screen height: @sHeight`
#### Example output:
`Screen height: 1080`

---
<a id="ssize"></a>
### `@sSize`
Pixel size of the screen.

**Info:** The screen used will be the one that the program is currently occupying.
#### Usage:
- `log Screen size: @sSize`
#### Example output:
`Screen size: <1920, 1080>`

---
<a id="mouseposx"></a>
### `@mousePosX`
Relative X position of the mouse.

**Info:** This is relative to the bounds of the program window. If it is in windowed mode, this value will be negative when the mouse is to the left of the window.
#### Usage:
- `log Mouse X position: @mousePosX`

---
<a id="mouseposy"></a>
### `@mousePosY`
Relative Y position of the mouse.

**Info:** This is relative to the bounds of the program window. If it is in windowed mode, this value will be negative when the mouse is above the window.
#### Usage:
- `log Mouse Y position: @mousePosY`

---
<a id="mouseabsposx"></a>
### `@mouseAbsPosX`
Absolute X position of the mouse.
#### Usage:
- `log Mouse Absolute X position: @mouseAbsPosX`

---
<a id="mouseabsposy"></a>
### `@mouseAbsPosY`
Absolute Y position of the mouse.
#### Usage:
- `log Mouse Absolute Y position: @mouseAbsPosY`

---
<a id="mousepos"></a>
### `@mousePos`
Relative position of the mouse.
#### Usage:
- `log Mouse position: @mousePos`
#### Example output:
`Mouse position: <0, 0>`

---
<a id="mouseabspos"></a>
### `@mouseAbsPos`
Absolute position of the mouse.
#### Usage:
- `log Mouse Absolute position: @mouseAbsPos`
#### Example output:
`Mouse Absolute position: <560, 216>`

---
<a id="mouseDeltaX"></a>
### `@mouseDeltaX`
X delta displacement of the mouse.
#### Usage:
- `log Mouse Delta X: @mouseDeltaX`

---
<a id="mouseDeltaY"></a>
### `@mouseDeltaY`
Y delta displacement of the mouse.
#### Usage:
- `log Mouse Delta Y: @mouseDeltaY`

---
<a id="mouseDelta"></a>
### `@mouseDelta`
Delta displacement of the mouse.
#### Usage:
- `log Mouse Delta: @mouseDelta`

---
<a id="dt"></a>
### `@dt`
Frame time (Delta Time).
#### Usage:
- `log Frame time: @dt`
- `if keydown w: movez +@dt`
#### Example output:
`Frame time: 16.666667`

---
<a id="posx"></a>
### `@posX`
X position of the attached object.
#### Usage:
- `log X position: @posX`
#### Example output:
`X position: 2`

---
<a id="posy"></a>
### `@posY`
Y position of the attached object.
#### Usage:
- `log Y position: @posY`
#### Example output:
`Y position: 4`

---
<a id="posz"></a>
### `@posZ`
Z position of the attached object.
#### Usage:
- `log Z position: @posZ`
#### Example output:
`Z position: 6`

---
<a id="sizex"></a>
### `@sizeX`
X size of the attached object.
#### Usage:
- `log X size: @sizeX`
#### Example output:
`X size: 2`

---
<a id="sizey"></a>
### `@sizeY`
Y size of the attached object.
#### Usage:
- `log Y size: @sizeY`
#### Example output:
`Y size: 4`

---
<a id="sizez"></a>
### `@sizeZ`
Z size of the attached object.
#### Usage:
- `log Z size: @sizeZ`
#### Example output:
`Z size: 6`

---
<a id="pos"></a>
### `@pos`
Position of the attached object.
#### Usage:
- `log Position: @pos`
#### Example output:
`Position: <2, 4, 6>`

---
<a id="size"></a>
### `@size`
Size of the attached object.
#### Usage:
- `log Size: @size`
#### Example output:
`Size: <2, 4, 6>`

---
<a id="math.tau"></a>
### `@MATH.tau`
Mathematical constant Tau
#### Usage:
- `log Tau: @MATH.tau`
#### Example output:
`Tau: 6.283185`

---
<a id="math.pi"></a>
### `@MATH.pi`
Mathematical constant Pi
#### Usage:
- `log Pi: @MATH.pi`
#### Example output:
`Pi: 3.141593`

---
<a id="math.e"></a>
### `@MATH.e`
Mathematical constant E
#### Usage:
- `log E: @MATH.e`
#### Example output:
`E: 2.718282`

---
<a id="esc"></a>
### `@\`
Escape character
#### Usage:
- `log Escaped position: @@\pos`
- `inline log Escaped &@\& ampersands!`
#### Example output:
- `Escaped position: @pos`<br>
- `Escaped && ampersands!`