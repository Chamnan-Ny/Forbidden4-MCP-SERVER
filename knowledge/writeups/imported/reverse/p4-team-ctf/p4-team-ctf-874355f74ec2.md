# danklang

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D35CDE439B644EDB`
> Repository: p4-team/ctf
> Original path: 2015-11-28-9447/danklang/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-11-28-9447/danklang/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2015 11 28 9447
**Difficulty:** 

## Description

if you see this task while scroling you have been visited by the reversing task of the 9447 ctf good flags and points will come to you but only if you submit '<REDACTED_FLAG>' to this task. main.dc PL ENG Przepełnione memami zadanie (co widać nawet po wstępie). Dostajemy długi kod w nieistniejącym języku. Ciężko go czytać, więc zaczynamy od przepisania go literalnie do pythona: main1.py. Widać że jest niesamowicie nieoptymalny - więc po prostu uruchomienie kodu main1.py prawdopodobnie nie skończyłoby się za naszego życia (a na pewno nie w trakcie trwania CTFa) Rozpoczynamy rozpoznawanie funkcji które można zoptymalizować: Na przykład to nic innego niż fibonacci(memes) % 987654321 Jako

## Concept

if you see this task while scroling you have been visited by the reversing task of the 9447 ctf good flags and points will come to you but only if you submit '<REDACTED_FLAG>' to this task. main.dc PL ENG Przepełnione memami zadanie (co widać nawet po wstępie). Dostajemy długi kod w nieistniejącym języku. Ciężko go czytać, więc zaczynamy od przepisania go literalnie do pythona: main1.py. Widać że jest niesamowicie nieoptymalny - więc po prostu uruchomienie kodu main1.py prawdopodobnie nie skończyłoby się za naszego życia (a na pewno nie w trakcie trwania CTFa) Rozpoczynamy rozpoznawanie funkcji które można zoptymalizować: Na przykład to nic innego niż fibonacci(memes) % 987654321 Jako

## Objective

Reproduce the documented solution for danklang and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- danklang (re, 100p)
- danklang (re, 100p) (command 2)
- danklang (re, 100p) (command 3)
- ENG version

## Tools

python

## Phases

### analysis: danklang (re, 100p)

if you see this task while scroling you have been visited by the reversing task of the 9447 ctf good flags and points will come to you but only if you submit '<REDACTED_FLAG>' to this task. main.dc PL ENG Przepełnione memami zadanie (co widać nawet po wstępie). Dostajemy długi kod w nieistniejącym języku. Ciężko go czytać, więc zaczynamy od przepisania go literalnie do pythona: main1.py. Widać że jest niesamowicie nieoptymalny - więc po prostu uruchomienie kodu main1.py prawdopodobnie nie

```python
def brotherman(memes):
    hues = 0
    if memes != 0:
        if memes < 3:
            return 1
        else:
            wew = brotherman(memes - 1)
            hues = wew
            wew = brotherman(memes - 2)
            hues += wew
    return hues % 987654321
```

### analysis: danklang (re, 100p) (command 2)

if you see this task while scroling you have been visited by the reversing task of the 9447 ctf good flags and points will come to you but only if you submit '<REDACTED_FLAG>' to this task. main.dc PL ENG Przepełnione memami zadanie (co widać nawet po wstępie). Dostajemy długi kod w nieistniejącym języku. Ciężko go czytać, więc zaczynamy od przepisania go literalnie do pythona: main1.py. Widać że jest niesamowicie nieoptymalny - więc po prostu uruchomienie kodu main1.py prawdopodobnie nie

```python
def precompute_fibonacci_mod_987654321():
    table = []
    N = 13379447+1
    result = [0] * N
    result[1] = 1
    for i in xrange(2, N):
        result[i] = (result[i-2] + result[i-1]) % 987654321
    return result

precomputed_fibonacci = precompute_fibonacci_mod_987654321()

def fibonacci_mod_987654321(number):
    return precomputed_fibonacci[number]
```

### analysis: danklang (re, 100p) (command 3)

if you see this task while scroling you have been visited by the reversing task of the 9447 ctf good flags and points will come to you but only if you submit '<REDACTED_FLAG>' to this task. main.dc PL ENG Przepełnione memami zadanie (co widać nawet po wstępie). Dostajemy długi kod w nieistniejącym języku. Ciężko go czytać, więc zaczynamy od przepisania go literalnie do pythona: main1.py. Widać że jest niesamowicie nieoptymalny - więc po prostu uruchomienie kodu main1.py prawdopodobnie nie

```python
def fail(memes, calcium):
    dank = True
    if calcium < memes:
        if memes % calcium == 0:
            dank = False
        else:
            wew = fail(memes, calcium + 1)
            dank = wew
    return dank
```

### analysis: ENG version

Task full of memes (which you can see even from the task description). We get a long code in a made-up language. It's difficult to read so we rewrite it to python: main1.py. It is clear that it's not optimal and execution of main1.py would not finish before we die (and for sure not before CTF ends). We start with trying to recognize some function we could optimize: For example this function is fibonacci(memes) % 987654321: And since the memes variable is not so big, we can simply calculate all v

```python
def brotherman(memes):
    hues = 0
    if memes != 0:
        if memes < 3:
            return 1
        else:
            wew = brotherman(memes - 1)
            hues = wew
            wew = brotherman(memes - 2)
            hues += wew
    return hues % 987654321
```

### analysis: ENG version (command 2)

Task full of memes (which you can see even from the task description). We get a long code in a made-up language. It's difficult to read so we rewrite it to python: main1.py. It is clear that it's not optimal and execution of main1.py would not finish before we die (and for sure not before CTF ends). We start with trying to recognize some function we could optimize: For example this function is fibonacci(memes) % 987654321: And since the memes variable is not so big, we can simply calculate all v

```python
def precompute_fibonacci_mod_987654321():
    table = []
    N = 13379447+1
    result = [0] * N
    result[1] = 1
    for i in xrange(2, N):
        result[i] = (result[i-2] + result[i-1]) % 987654321
    return result

precomputed_fibonacci = precompute_fibonacci_mod_987654321()

def fibonacci_mod_987654321(number):
    return precomputed_fibonacci[number]
```

### analysis: ENG version (command 3)

Task full of memes (which you can see even from the task description). We get a long code in a made-up language. It's difficult to read so we rewrite it to python: main1.py. It is clear that it's not optimal and execution of main1.py would not finish before we die (and for sure not before CTF ends). We start with trying to recognize some function we could optimize: For example this function is fibonacci(memes) % 987654321: And since the memes variable is not so big, we can simply calculate all v

```python
def fail(memes, calcium):
    dank = True
    if calcium < memes:
        if memes % calcium == 0:
            dank = False
        else:
            wew = fail(memes, calcium + 1)
            dank = wew
    return dank
```

## Source

- Repository: `p4-team/ctf`
- Path: `2015-11-28-9447/danklang/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-11-28-9447/danklang/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
