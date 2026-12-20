# ANSI Escape Sequences

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6979ED9A51691FCF`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/GalaxySnail/gist/ANSI.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/GalaxySnail/gist/ANSI.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

[comment]: # (https://gist.github.com/fnky/458719343aabd01cfb17a3a4f7296797/be1f5afaeb7996c5d966039d88108f45b0f58e0f)

## Concept

[comment]: # (https://gist.github.com/fnky/458719343aabd01cfb17a3a4f7296797/be1f5afaeb7996c5d966039d88108f45b0f58e0f)

## Objective

Reproduce the documented solution for ANSI Escape Sequences and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 8-16 Colors
- Keyboard Strings

## Tools

strings

## Phases

### analysis: 8-16 Colors

Note: the _Reset_ color is the reset code that resets _all_ colors and text effects, Use _Default_ color to reset colors only. Most terminals, apart from the basic set of 8 colors, also support the "bright" or "bold" colors. These have their own set of codes, mirroring the normal colors, but with an additional ;1 in their codes: Terminals that support the aixterm specification provides bright versions of the ISO colors, without the need to use the bold modifier:

```bash
# Set style to bold, red foreground.
\x1b[1;31mHello
# Set style to dimmed white foreground with red background.
\x1b[2;37;41mWorld
```

### analysis: Keyboard Strings

Redefines a keyboard key to a specified string. The parameters for this escape sequence are defined as follows: code is one or more of the values listed in the following table. These values represent keyboard keys and key combinations. When using these values in a command, you must type the semicolons shown in this table in addition to the semicolons required by the escape sequence. The codes in parentheses are not available on some keyboards. ANSI.SYS will not interpret the codes in parentheses

```bash
ESC[{code};{string};{...}p
```

**Expected:** shown in this table in addition to the semicolons required by the escape sequence.

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/GalaxySnail/gist/ANSI.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/GalaxySnail/gist/ANSI.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
