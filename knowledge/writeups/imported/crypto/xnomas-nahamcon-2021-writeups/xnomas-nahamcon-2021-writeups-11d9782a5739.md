# Warmups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD574B50C4408AAC`
> Repository: xnomas/Nahamcon-2021-Writeups
> Original path: The_warmups/README.md
> Source: https://github.com/xnomas/Nahamcon-2021-Writeups/blob/b043e15b29b0613b1f5748449a934c4a180fcdf8/The_warmups/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

I use Windows, so I just ran it: Just click through the second, and here we go: Nice!

## Concept

I use Windows, so I just ran it: Just click through the second, and here we go: Nice!

## Objective

Reproduce the documented solution for Warmups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Chicken wings
- Shoelaces
- Buzz
- Buzz (command 2)

## Tools

python, strings, file

## Phases

### analysis: Chicken wings

We have this encoded flag:

Documented artifact:
<REDACTED_FLAG>

**Expected:** ♐●♋♑❀♏📁🖮🖲📂♍♏⌛🖰♐🖮📂🖰📂🖰🖰♍📁🗏🖮🖰♌📂♍📁♋🗏♌♎♍🖲♏❝

### analysis: Shoelaces

We have an image of shoelaces, I just ran strings, that's my instinct to check for a flag right away:

```bash
strings shoelaces.jpg | grep flag

<REDACTED_FLAG>
```

### analysis: Buzz

They zzzzzzzz, just use 7z x on the file:

```bash
7z x buzz

7-Zip [64] 16.02 : Copyright (c) 1999-2016 Igor Pavlov : 2016-05-21
p7zip Version 16.02 (locale=en_US.UTF-8,Utf16=on,HugeFiles=on,64 bits,3 CPUs Intel(R) Core(TM) i7-8550U CPU @ 1.80GHz (806EA),ASM,AES-NI)

Scanning the drive for archives:
1 file, 45 bytes (1 KiB)

Extracting archive: buzz
--
Path = buzz
Type = Z

Everything is Ok

Size:       39
Compressed: 45
```

**Expected:** You know, that sound that bumblebees make?

### analysis: Buzz (command 2)

They zzzzzzzz, just use 7z x on the file:

```bash
cat buzz~
<REDACTED_FLAG>
```

**Expected:** You know, that sound that bumblebees make?

### analysis: Pollex

We have an image:

**Expected:** 👍

Download the file below.

### analysis: esab64

Try reconstructing it. esab64 is kind of like base64 isn't it?

```bash
python3
Python 3.7.4 (default, Jul 11 2019, 10:43:21)
[GCC 8.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> with open('esab64','rt') as file:
...      todebase = file.readlines()
...
>>> todebase
['mxWYntnZiVjMxEjY0kDOhZWZ4cjYxIGZwQmY2ATMxEzNlFjNl13X']
>>> todebase[0][::-1]
'X31lNjFlNzExMTA2YmQwZGIxYjc4ZWZhODk0YjExMjViZntnYWxm'
>>> import base64
>>> base64.b64decode(todebase[0][::-1])
b'_}e61e711106bd0db1b78efa894b1125bf{galf'
>>> base64.b64decode(todebase[0][::-1])[::-1]
b'<REDACTED_FLAG>_'
```

## Source

- Repository: `xnomas/Nahamcon-2021-Writeups`
- Path: `The_warmups/README.md`
- Commit: `b043e15b29b0613b1f5748449a934c4a180fcdf8`
- URL: https://github.com/xnomas/Nahamcon-2021-Writeups/blob/b043e15b29b0613b1f5748449a934c4a180fcdf8/The_warmups/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
