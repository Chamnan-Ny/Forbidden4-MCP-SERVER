# Episode 3: Challenge 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E02CFBEDDF6C6FC6`
> Repository: Dvd848/CTFs
> Original path: 2022_H4CK1NG_G00GL3/e03c02.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_H4CK1NG_G00GL3/e03c02.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** 2022 H 4 CK 1 NG G 00 GL 3
**Difficulty:** 

## Description

You got in, but can you get out? Better run fast. socat FILE:tty,raw,echo=0 TCP:shell-sprinter.h4ck.ctfcompetition.com:1337 (Shift+Q to quit) Hint: If you ain't cheating, you ain't trying

## Concept

You got in, but can you get out? Better run fast. socat FILE:tty,raw,echo=0 TCP:shell-sprinter.h4ck.ctfcompetition.com:1337 (Shift+Q to quit) Hint: If you ain't cheating, you ain't trying

## Objective

Reproduce the documented solution for Episode 3: Challenge 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

socat, python, file

## Phases

### exploitation: Solution

Let's connect to the server: It's actually a fairly fun ASCII-based game: We can go on and on, but the instructions told us to cheat, so let's try some famous cheating codes. Guess what happens when you enter the Konami Code (up, up, down, down, left, right, left, right, B, A and Enter): We get a Python shell! It's a restricted shell with a character limit of 70 characters and many blocked commands: Moreover, the shell does not remember commands across attempts, so we can't make assignments to v

```bash
#######################################################
\ You wake up in an unfamiliar place. Or rather, it   \
\ seems familiar but somehow... not. Like a place     \
\ you’ve visited a thousand times but now rendered in \
\ a dream. You’re in a dark corridor, your small orb  \
\ of light illuminates only the faded green linoleum  \
\ that drops away into blackness. You check your      \
\ pockets. Nothing. You’re alone.                     \
\                                                     \
\                                                     \
\ You begin to walk, only to encounter... a blank     \
\ wall. The smooth, cream facade blocks your way      \
\ abruptly. You follow it, skirting the wall closely  \
\ and discover a fork in the corridor. ‘Ok. This is a \
\ maze.’ As you pause to take stock you hear the      \
\ knocking of even footsteps. They’re growing closer. \
\ The sound is innocuous, but you feel a surge of     \
\ panic. It starts in the back of your head and       \
\ washes over you in a hot wave. You’re not sure how, \
\ but you know it is time to leave. On an instinctual \
\ level, you know. It’s time to escape...             \
\                                                     \
\                                                     \
#######################################################
```

**Expected:** \ system("ls")                                        \
\ name 'system' is not defined                        \

### exploitation: Solution (command 2)

Let's connect to the server: It's actually a fairly fun ASCII-based game: We can go on and on, but the instructions told us to cheat, so let's try some famous cheating codes. Guess what happens when you enter the Konami Code (up, up, down, down, left, right, left, right, B, A and Enter): We get a Python shell! It's a restricted shell with a character limit of 70 characters and many blocked commands: Moreover, the shell does not remember commands across attempts, so we can't make assignments to v

Documented artifact:
\\ @scape_986e080b ]=~~-###############################
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\            --------------                           \
\            |........|...|                           \
\            |@..|....|...|                           \
\            |...|........|                           \
\            |....@...|...|                           \ Energy Level: Fine
\            ---------|...|                           \
\                     |...---O       |---=----        \ )=[Inventory]=~--------
\                     |............  |.......|        \  1. Datakey [trs80]
\

**Expected:** \ system("ls")                                        \
\ name 'system' is not defined                        \

### exploitation: Solution (command 3)

Let's connect to the server: It's actually a fairly fun ASCII-based game: We can go on and on, but the instructions told us to cheat, so let's try some famous cheating codes. Guess what happens when you enter the Konami Code (up, up, down, down, left, right, left, right, B, A and Enter): We get a Python shell! It's a restricted shell with a character limit of 70 characters and many blocked commands: Moreover, the shell does not remember commands across attempts, so we can't make assignments to v

Documented artifact:
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\                                                     \
\

**Expected:** \ system("ls")                                        \
\ name 'system' is not defined                        \

## Source

- Repository: `Dvd848/CTFs`
- Path: `2022_H4CK1NG_G00GL3/e03c02.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_H4CK1NG_G00GL3/e03c02.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
