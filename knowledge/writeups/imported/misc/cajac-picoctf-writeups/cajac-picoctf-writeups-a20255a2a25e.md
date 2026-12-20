# mus1c

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-258A88E8A26CC5F7`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/General_Skills/mus1c.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/mus1c.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/15

## Concept

Challenge link: https://learn.cylabacademy.org/library/15

## Objective

Reproduce the documented solution for mus1c and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/15

**Expected:** Level: Medium
Tags: picoCTF 2019, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DANNY

Description:
I wrote you a song. Put it in the <REDACTED_FLAG>

Hints:
1. Do you think you can master rockstar?

### exploitation: Solution

Let's start by checking the contents of the file. After some googling I understood that this is the programming language Rockstar with an online emulator available. Copy and paste the source code above in the emulator and click the Rock!-button. You get the following in the output pane: This looks like ASCII-values and a short Python-script can compile the flag for us. Finally we run the script to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Mus1c]
└─$ cat lyrics.txt
Pico's a CTFFFFFFF
my mind is waitin
It's waitin

Put my mind of Pico into This
my flag is not found
put This into my flag
put my flag into Pico

shout Pico
shout Pico
shout Pico

My song's something
put Pico into This

Knock This down, down, down
put This into CTF

shout CTF
my lyric is nothing
Put This without my song into my lyric
Knock my lyric down, down, down

shout my lyric

Put my lyric into This
Put my song with This into my lyric
Knock my lyric down

shout my lyric

Build my lyric up, up ,up

shout my lyric
shout Pico
shout It

Pico CTF is fun
security is important
Fun is fun
Put security with fun into Pico CTF
Build Fun up
shout fun times Pico CTF
put fun times Pico CTF into my song

build it up

shout it
shout it

build it up, up
shout it
shout Pico
```

**Expected:** 114
114
114
111
99
107
110
114
110
48
49
49
51
114
Program completed in 168 ms

### exploitation: Solution (command 2)

Let's start by checking the contents of the file. After some googling I understood that this is the programming language Rockstar with an online emulator available. Copy and paste the source code above in the emulator and click the Rock!-button. You get the following in the output pane: This looks like ASCII-values and a short Python-script can compile the flag for us. Finally we run the script to get the flag. For additional information, please see the references below.

```python
#!/usr/bin/python

ascii = [114, 114, 114, 111, 99, 107, 110, 114, 110, 48, 49, 49, 51, 114]

print(f"<REDACTED_FLAG>''.join(map(chr, ascii))}}}")
```

**Expected:** 114
114
114
111
99
107
110
114
110
48
49
49
51
114
Program completed in 168 ms

### exploitation: Solution (command 3)

Let's start by checking the contents of the file. After some googling I understood that this is the programming language Rockstar with an online emulator available. Copy and paste the source code above in the emulator and click the Rock!-button. You get the following in the output pane: This looks like ASCII-values and a short Python-script can compile the flag for us. Finally we run the script to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Mus1c]
└─$ ./decode.py
<REDACTED_FLAG>
```

**Expected:** 114
114
114
111
99
107
110
114
110
48
49
49
51
114
Program completed in 168 ms

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/General_Skills/mus1c.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/mus1c.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
