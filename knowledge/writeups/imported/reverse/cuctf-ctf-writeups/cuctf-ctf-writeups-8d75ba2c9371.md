# mcflagchecker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DEA28C903B98FD53`
> Repository: CUCTF/ctf-writeups
> Original path: lactf-2025/rev/mcflagchecker/mcflagchecker-writeup.md
> Source: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/lactf-2025/rev/mcflagchecker/mcflagchecker-writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Lactf 2025
**Difficulty:** 

## Description

MC Flag Checker* is a reversing challenge that takes the form of a Minecraft datapack with the role of checking if a certain flag is correct or not. The pack can be installed into a game save and run with the /function chall:check_flag command. Minecraft datapacks allow players to extend the game's core mechanics with custom resources and logic without directly modifying the game's code. They usually contain asset files like textures and sounds as well as .mcfunction files which are just a set of in-game commands that are run sequentially when the function is invoked. Although mcfunction files look like code, their purely procedural nature and reliance on in-game commands means implementing

## Concept

MC Flag Checker* is a reversing challenge that takes the form of a Minecraft datapack with the role of checking if a certain flag is correct or not. The pack can be installed into a game save and run with the /function chall:check_flag command. Minecraft datapacks allow players to extend the game's core mechanics with custom resources and logic without directly modifying the game's code. They usually contain asset files like textures and sounds as well as .mcfunction files which are just a set of in-game commands that are run sequentially when the function is invoked. Although mcfunction files look like code, their purely procedural nature and reliance on in-game commands means implementing

## Objective

Reproduce the documented solution for mcflagchecker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial observations
- Reverse-engineering Minecraft function code
- Reverse-engineering Minecraft function code (command 2)
- Decompiling mcfunction code

## Tools

python, file

## Phases

### analysis: Initial observations

Upon first running the function, nothing seems to be happening. The function doesn't even take any input, meaning the first challenge is to figure out how to pass the flag we want to check to the function. Looking at the provided archive's directory structure, we can see that the pack is primarily composed of the previously mentioned .mcfunction files: The names of some of these files (else4.mcfunction, for006.mcfunction, while1.mcfunction, ...) suggest that this pack was initially written in a

Documented artifact:
data
├── chall
│   └── functions
│       ├── check_flag.mcfunction
│       ├── f1.mcfunction
│       ├── f2.mcfunction
│       ├── f3.mcfunction
│       ├── f4.mcfunction
│       ├── f5.mcfunction
│       ├── f6.mcfunction
│       ├── line007
│       │   └── while1.mcfunction
│       ├── line019
│       │   └── execute2.mcfunction
│       ├── line028
│       │   ├── else4.mcfunction
│       │   ├── else5.mcfunction
│       │   └── execute3.mcfunction
│       ├── line049
│       │   └── for006.mcfunction
│       ├── line1771
│       │   └── execute7.mcfunction
│       └── reset.mcfunction
└── minecraft
    └── tags
        └── functions
            ├── load.json
            └── tick.json

### analysis: Reverse-engineering Minecraft function code

As stated earlier, mcfunction files lack many features you would expect in any programming language. There are no if statements, no while or for loops, and there isn't even a clear concept of "variables" as we know them. Function calls sort of exist, but there is no concept of scope, and you can't directly pass parameters into functions or return values from them. Datapacks get around this by hijacking certain game mechanics to re-implement these essential features. As briefly mentioned earlier,

Documented artifact:
scoreboard players operation Global Param0 = Global var2
scoreboard players operation Global Param1 = Global var1
function chall:f1
scoreboard players operation Global var3 = Global ReturnValue
scoreboard players operation Global Reg0 = Global var3

**Expected:** return values from them.

### analysis: Reverse-engineering Minecraft function code (command 2)

As stated earlier, mcfunction files lack many features you would expect in any programming language. There are no if statements, no while or for loops, and there isn't even a clear concept of "variables" as we know them. Function calls sort of exist, but there is no concept of scope, and you can't directly pass parameters into functions or return values from them. Datapacks get around this by hijacking certain game mechanics to re-implement these essential features. As briefly mentioned earlier,

Documented artifact:
var3 = f1(var2, var1)
Reg0 = var3

**Expected:** return values from them.

### analysis: Decompiling mcfunction code

To simplify the code, I wrote a simple Python script that replaces certain commonly used commands with equivalent Python code. For example, scoreboard players operation could easily be replaced by a simple assignment and/or operation depending on the arguments of the command. A strange quirk about the code I discovered was that variables and constants used the scoreboard differently. Variables were replaced by objectives named like them, and their value was stored as the score of the player name

```text
def check_flag():
    Global['var1'] = 106
    Global['Param0'] = Global['var1']
    f4()
    Global['var1'] = Global['ReturnValue']
    Global['var2'] = Global['Reg0']
    Global['Param0'] = Global['var2']
    Global['Param1'] = Global['var1']
    f1()
    Global['var3'] = Global['ReturnValue']
    Global['Reg0'] = Global['var3']
    Global['Param0'] = Global['var1']
    f4()
    Global['var1'] = Global['ReturnValue']
    Global['var2'] = Global['Reg1']
    Global['Param0'] = Global['var2']
    Global['Param1'] = Global['var1']
    f1()
    Global['var3'] = Global['ReturnValue']
    Global['Reg1'] = Global['var3']
```

### analysis: Decompiling mcfunction code (command 2)

To simplify the code, I wrote a simple Python script that replaces certain commonly used commands with equivalent Python code. For example, scoreboard players operation could easily be replaced by a simple assignment and/or operation depending on the arguments of the command. A strange quirk about the code I discovered was that variables and constants used the scoreboard differently. Variables were replaced by objectives named like them, and their value was stored as the score of the player name

```text
def f3():
    Global['y'] = Global['Param1']
    Global['x'] = Global['Param0']
    Global['f3_scratch0'] = 1
    if Global['x'] > Global['y']: line019_execute2()
    if Global['f3_scratch0'] >= 1: Global['ReturnValue'] = Global['y']

def line019_execute2():
    Global['ReturnValue'] = Global['x']
    Global['f3_scratch0'] = 0
```

### analysis: Decompiling mcfunction code (command 3)

To simplify the code, I wrote a simple Python script that replaces certain commonly used commands with equivalent Python code. For example, scoreboard players operation could easily be replaced by a simple assignment and/or operation depending on the arguments of the command. A strange quirk about the code I discovered was that variables and constants used the scoreboard differently. Variables were replaced by objectives named like them, and their value was stored as the score of the player name

```text
def f3(x, y):
	scratch0 = 1
    if x > y:
	    return x
	    scratch0 = 0
    if scratch0 >= 1:
	    return y
```

### flag_recovery: Finding the flag

After putting it all together, I ran my completed solution script. Keep in mind that at this point, I had no confirmation that my assumption about registers being the flag input was correct. I also didn't know if my reverse engineered code had diverged from what the original datapack was doing in even the slightest of ways which would totally ruin the result. Even the assumption that the flag was ASCII-encoded could have been wrong. Yet, against all odds, I was ecstatic to see the following text

**Expected:** <REDACTED_FLAG>
['give', '@s', 'minecraft:diamond', '4']
['say', '"You', 'get', '4', 'diamond"']

## Source

- Repository: `CUCTF/ctf-writeups`
- Path: `lactf-2025/rev/mcflagchecker/mcflagchecker-writeup.md`
- Commit: `735ab9bae56924b6ef14323a8f57b96076d0c19c`
- URL: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/lactf-2025/rev/mcflagchecker/mcflagchecker-writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
