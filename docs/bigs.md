# Bigs — Engine-specific Scripting Language

---

<h3 style="color:orange">WARNING</h3>
Most of this is subject to change, as it's still in the designing phase. Take it all with a grain of salt.

---

**Bigs** is BigEngine's primary text-based scripting language.<br>
It's how you have control over objects in BigEngine.<br>

In BigEngine, these are called "**Behaviors**", and are attached to objects.<br>

---

<h3 style="color:mediumseagreen">TIP</h3>
Bigs is almost completely **case insensitive**, but the elements that _are_ case sensitive will be mentioned as such.

---

Every behavior file adapts to what kind of object it's attached to. For example, a Prop will have different features compared to a Light. Props don't have a built-in "strength" value, but Lights do.

Fun fact: I chose the name "Bigs" cause I thought it was funny and sounds like Skips from Regular Show.

---

<h3 style="color:mediumturquoise">NOTE</h3>
`//` is the prefix for a comment, but it can only be added at the beginning of lines.<br>
These docs are written assuming you have at least a little bit of knowledge about writing code. If you don't, don't worry! I try not to get too lost in the sauce.

---

One more important thing to note, there is no indentation in Bigs. It is all inline.

## Table of contents

- [Getting Started](#getting-started)
- [Hello World](#hello-world)
- [Variables](#variables)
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
  <summary><a href="#built-in-vars">Built-in Variable Reference</a></summary>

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

## Getting started

Create a file in your Assets folder named `Behavior.bigs`, or `Behaviour.bigs` if you're not american. See, I'm inclusive!<br>
When you're ready to begin, open it up in the text editor of your choosing.

One good text editor is <a href="https://notepad-plus-plus.org/" target="_blank">Notepad++</a>.

Behaviors are structured into **3 sections**, written as follows:

```bigs
--start
...

--update
...

--end
...
```

- `start` fires at the start of the program/scene.<br>
- `update` fires every frame.<br>
- `end` fires at the end of the program/scene.<br>

You can omit these when you don't need them, but at least one of them is required for a behavior to do anything.

## Hello World

A simple Hello World behavior would look like this:

```bigs
// Hello world script :)
--start
log Hello World!
```

---

<h3 style="color:mediumseagreen">TIP</h3>
`//` is the prefix for a comment, but it can only be added at the beginning of lines.<br>
They are ignored by the application, and can be used to document your code.

---

The `log` keyword is used to print messages to the console.

Finally, in the editor, attach Behavior.bigs (or Behaviour.bigs) to an object in the editor by drag and dropping the file over the object's icon in the object list. A behavior icon should then appear on the bottom right corner of the object's icon.

When you now run your program, `Hello World!` will appear in the console when you click play! Very exciting.

## Variables
Variables allow you to reuse and alter a value by it's label.<br>
You can think of variables like an envelope with a written label on it, and the stuff inside is it's value.<br>

> [!IMPORTANT]
> Variables are one of the main things that are **case sensitive**. Use them with that in mind!

In Bigs, There are 2 main kinds of variables:
- `$` User variables
- `@` Built-in variables

Any variable requires it's prefix (`$` or `@`) when referring to their labels.

User variables are ones you create in your own behaviors.<br>
Example: `$health`

Built-in variables are ones provided by BigEngine, such as:
- The object's properties
- The program's properties
- The screen width and height
- The mouse cursor's position
- The current framerate
- Math constants like Pi, Tau, and E

etc.

You can view a list of every built-in variable [here](#built-in-vars).

To create or change a variable, the structure looks like this:
```bigs
--start
set $label: value
```


## `if` Statements
An `if` statement is a way to only fire a set of actions when you want them to.<br>


For example, for an interaction key like E, you could do:

```bigs
--update
if keypress E: log Interaction detected!
```

---

<h3 style="color:mediumturquoise">NOTE</h3>
For user input, these `if` statements always need to run in the `--update` section, so that it can always perform the comparison.

---

Now this will only log "Interaction detected!" when you press the E key at any time.

You can also use `if` statements to compare a value, such as health:

```bigs
// create a variable called "health", with a value of 100
--start
set $health 100

--update
if $health =0: log You died!
```

You can see that this one uses a variable, `$health`. Most times you will.<br>
In this case, it will repeatedly log "You died!" in the console when that value hits 0, to constantly remind you of your failure.

<br>

## Keyword Reference
A reference for every keyword you can currently use.

<a id="log"></a>
### `log` - Logs a message in the console.
Usage: `log Text`<br>
Output: `Text`

<a id="logwarn"></a>
### `logwarn` - Logs a warning in the console.
Usage: `logerr Text`<br>
Output: `WARN: Text`

<a id="logerr"></a>
### `logerr` - Logs an error in the console.
Usage: `logerr Text`<br>
Output: `ERROR: Text`

<a id="move"></a>
### `move` - Moves the object attached to the behavior.
#### Aliases:
- `pos`: Moves by every axis.
- `posX`: Moves by the X axis only.
- `posY`: Moves by the Y axis only.
- `posZ`: Moves by the Z axis only.
- `posXY`: Moves by the X and Y axes.
- `posXZ`: Moves by the X and Z axes.
- `posYZ`: Moves by the Y and Z axes.
#### Usage:
- `rot +1` - Adds 1 to every axis.<br>
- `rot -1` - Subtracts 1 from every axis.<br>
- `rotX *3` - Multiplies the X axis by 3.<br>
- `rotYZ *5` - Multiplies Y and Z axes by 5.<br>

<a id="rot"></a>
### `rot` - Rotates the object attached to the behavior. (Euler)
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
### `size` - Scales the object attached to the behavior.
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
### `if` - Fires an action depending on a condition.
Usage: `if condition: action`<br>
Example: `if @posY >0: moveY -0.05`<br>

<a id="inline"></a>
### `inline` - Fires a series of actions separated by `&&`.
Usage: `inline action && action && ...`<br>
Example: `inline moveX +5 && log Moved 5 spaces rightwards.`

<a id="quit"></a>
### `quit` - Closes the application.
Usage: `quit`<br>

<br>

<a id="built-in-vars"></a>
## Built-in Variables Reference
A reference for every built-in variable you can currently use.

<a id="fps"></a>
### `@fps` - Current framerate.
#### Usage:
- `log FPS: @fps`
- `if @fps <60: log Conductor, we have a problem.`
#### Example output:
`FPS: 60`

<a id="br"></a>
### `@br` - Line break.
#### Usage:
- `log This is a@brline break.`
#### Example output:
```
This is a
line break.
```

<a id="wwidth"></a>
### `@wWidth` - Pixel width of the program window.
#### Usage:
- `log Window width: @wWidth`
#### Example output:
`Window height: 800`

<a id="wheight"></a>
### `@wHeight` - Pixel height of the program window.
#### Usage:
- `log Window height: @wHeight`
#### Example output:
`Window height: 600`

<a id="wsize"></a>
### `@wSize` - Pixel size of the program window.
#### Usage:
- `log Window height: @wSize`
#### Example output:
`Window height: <800, 600>`

<a id="wposx"></a>
### `@wPosX` - Pixel X position of the program window.
#### Usage:
- `log Window X position: @wPosX`
#### Example output:
`Window X position: 560`

<a id="wposy"></a>
### `@wPosY` - Pixel Y position of the program window.
#### Usage:
- `log Window Y position: @wPosY`
#### Example output:
`Window X position: 216`

<a id="wpos"></a>
### `@wPos` - Pixel position of the program window.
#### Usage:
- `log Window position: @wPos`
#### Example output:
`Window position: <560, 216>`

<a id="swidth"></a>
### `@sWidth` - Pixel width of the screen.
**Info:** The screen used will be the one that the program is currently occupying.
#### Usage:
- `log Screen width: @sWidth`
#### Example output:
`Screen width: 1920`

<a id="sheight"></a>
### `@sHeight` - Pixel height of the screen.
**Info:** The screen used will be the one that the program is currently occupying.
#### Usage:
- `log Screen height: @sHeight`
#### Example output:
`Screen height: 1080`

<a id="ssize"></a>
### `@sSize` - Pixel size of the screen.
**Info:** The screen used will be the one that the program is currently occupying.
#### Usage:
- `log Screen size: @sSize`
#### Example output:
`Screen size: <1920, 1080>`

<a id="mouseposx"></a>
### `@mousePosX` - Relative X position of the mouse.
**Info:** This is relative to the bounds of the program window. If it is in windowed mode, this value will be negative when the mouse is to the left of the window.
### Usage:
- `log Mouse X position: @mousePosX`

<a id="mouseposy"></a>
### `@mousePosY` - Relative Y position of the mouse.
**Info:** This is relative to the bounds of the program window. If it is in windowed mode, this value will be negative when the mouse is above the window.
#### Usage:
- `log Mouse Y position: @mousePosY`

<a id="mouseabsposx"></a>
### `@mouseAbsPosX` - Absolute X position of the mouse.
#### Usage:
- `log Mouse Absolute X position: @mouseAbsPosX`

<a id="mouseabsposy"></a>
### `@mouseAbsPosY` - Absolute Y position of the mouse.
#### Usage:
- `log Mouse Absolute Y position: @mouseAbsPosY`

<a id="mousepos"></a>
### `@mousePos` - Relative position of the mouse.
#### Usage:
- `log Mouse position: @mousePos`
#### Example output:
`Mouse position: <0, 0>`

<a id="mouseabspos"></a>
### `@mouseAbsPos` - Absolute position of the mouse.
#### Usage:
- `log Mouse Absolute position: @mouseAbsPos`
#### Example output:
`Mouse Absolute position: <560, 216>`

<a id="mouseDeltaX"></a>
### `@mouseDeltaX` - X delta displacement of the mouse.
#### Usage:
- `log Mouse Delta X: @mouseDeltaX`

<a id="mouseDeltaY"></a>
### `@mouseDeltaY` - Y delta displacement of the mouse.
#### Usage:
- `log Mouse Delta Y: @mouseDeltaY`

<a id="mouseDelta"></a>
### `@mouseDeltaX` - Delta displacement of the mouse.
#### Usage:
- `log Mouse Delta: @mouseDelta`

<a id="dt"></a>
### `@dt` - Frame time (Delta Time).
#### Usage:
- `log Frame time: @dt`
- `if keydown w: movez +@dt`
#### Example output:
`Frame time: 16.666667`

<a id="posx"></a>
### `@posX` - X position of the attached object.
#### Usage:
- `log X position: @posX`
#### Example output:
`X position: 2`

<a id="posy"></a>
### `@posY` - Y position of the attached object.
#### Usage:
- `log Y position: @posY`
#### Example output:
`Y position: 4`

<a id="posz"></a>
### `@posZ` - Z position of the attached object.
#### Usage:
- `log Z position: @posZ`
#### Example output:
`Z position: 6`

<a id="sizex"></a>
### `@sizeX` - X size of the attached object.
#### Usage:
- `log X size: @sizeX`
#### Example output:
`X size: 2`

<a id="sizey"></a>
### `@sizeY` - Y size of the attached object.
#### Usage:
- `log Y size: @sizeY`
#### Example output:
`Y size: 4`

<a id="sizez"></a>
### `@sizeZ` - Z size of the attached object.
#### Usage:
- `log Z size: @sizeZ`
#### Example output:
`Z size: 6`

<a id="pos"></a>
### `@pos` - Position of the attached object.
#### Usage:
- `log Position: @pos`
#### Example output:
`Position: <2, 4, 6>`

<a id="size"></a>
### `@size` - Size of the attached object.
#### Usage:
- `log Size: @size`
#### Example output:
`Size: <2, 4, 6>`

<a id="math.tau"></a>
### `@MATH.tau` - Mathematical constant Tau
#### Usage:
- `log Tau: @MATH.tau`
#### Example output:
`Tau: 6.283185`

<a id="math.pi"></a>
### `@MATH.pi` - Mathematical constant Pi
#### Usage:
- `log Pi: @MATH.pi`
#### Example output:
`Pi: 3.141593`

<a id="math.e"></a>
### `@MATH.e` - Mathematical constant E
#### Usage:
- `log E: @MATH.e`
#### Example output:
`E: 2.718282`

<a id="esc"></a>
### `@\` - Escape character
#### Usage:
- `log Escaped position: @@\pos`
- `inline log Escaped &@\& ampersands!`
#### Example output:
- `Escaped position: @pos`<br>
- `Escaped && ampersands!`