---
id: challenge-warmups-32e232
name: Warmups
description: I use Windows, so I just ran it: Just click through the second, and here we go: Nice!
category: crypto
triggers: [warmups, aes, unknown]
tools: [python, strings, file]
artifacts: [.jpg]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-nahamcon-2021-writeups-11d9782a5739
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Warmups

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-nahamcon-2021-writeups-11d9782a5739.json` (`TECH-CD574B50C4408AAC`)
**Source validation:** `imported`

## When to use

- Warmups
- aes
- Unknown

## Steps

### 1. Chicken wings

We have this encoded flag: Documented artifact: <REDACTED_FLAG>

**Expected:** ♐●♋♑❀♏📁🖮🖲📂♍♏⌛🖰♐🖮📂🖰📂🖰🖰♍📁🗏🖮🖰♌📂♍📁♋🗏♌♎♍🖲♏❝

### 2. Shoelaces

We have an image of shoelaces, I just ran strings, that's my instinct to check for a flag right away:

```bash
strings shoelaces.jpg | grep flag

<REDACTED_FLAG>
```

### 3. Buzz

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

### 4. Buzz (command 2)

They zzzzzzzz, just use 7z x on the file:

```bash
cat buzz~
<REDACTED_FLAG>
```

**Expected:** You know, that sound that bumblebees make?

### 5. Pollex

We have an image:

**Expected:** 👍 Download the file below.

### 6. esab64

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

## Placeholders to review

`REDACTED_FLAG`, `ASM`, `GCC`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
