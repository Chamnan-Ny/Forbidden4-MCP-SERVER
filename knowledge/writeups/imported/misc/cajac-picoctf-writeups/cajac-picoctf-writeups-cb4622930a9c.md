# bytemancy 0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57E446D0CD67E354`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2026/General_Skills/bytemancy_0.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/bytemancy_0.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/742

## Concept

Challenge link: https://learn.cylabacademy.org/library/742

## Objective

Reproduce the documented solution for bytemancy 0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Get the flag

## Tools

netcat, python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/742

**Expected:** Level: Easy
Tags: General Skills, picoCTF 2026
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'syreal' Jones

Description:
Can you conjure the right bytes? The program's source code can be downloaded here.

Connect to the program with netcat:

$ nc xebec.cylabacademy.net 17808

Hints:
1. Solving this with a one-liner will help with the next challenge in this series

### exploitation: Solution

We start by checking out the Python source code: We are expected to send the ASCII decimal value 101 three times to get the flag. ASCII decimal 101 corresponds to a lower-case e: We can also see that decimal 101 corresponds to hexadecimal value 0x65.

```python
while(True):
  try:
    print('⊹──────[ BYTEMANCY-0 ]──────⊹')
    print("☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐")
    print()
    print('Send me ASCII DECIMAL 101, 101, 101, side-by-side, no space.')
    print()
    print("☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐")
    print('⊹─────────────⟡─────────────⊹')
    user_input = input('==> ')
    if user_input == "\x65\x65\x65":
      print(open("./flag.txt", "r").read())
      break
    else:
      print("That wasn't it. I got: " + str(user_input))
      print()
      print()
      print()
  except Exception as e:
    print(e)
    break
```

### exploitation: Solution (command 2)

We start by checking out the Python source code: We are expected to send the ASCII decimal value 101 three times to get the flag. ASCII decimal 101 corresponds to a lower-case e: We can also see that decimal 101 corresponds to hexadecimal value 0x65.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/bytemancy_1]
└─$ python -c 'print(chr(101))'
e
```

### flag_recovery: Get the flag

We can get the flag with Python: Or with echo using the hexadecimal values: Or finally with echo using the ASCII-values, i.e. the letter e: For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/bytemancy_0]
└─$ python -c 'print(chr(101) * 3)' | nc xebec.cylabacademy.net 17808
⊹──────[ BYTEMANCY-0 ]──────⊹
☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐

Send me ASCII DECIMAL 101, 101, 101, side-by-side, no space.

☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐
⊹─────────────⟡─────────────⊹
==> academy{}
```

### flag_recovery: Get the flag (command 2)

We can get the flag with Python: Or with echo using the hexadecimal values: Or finally with echo using the ASCII-values, i.e. the letter e: For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/bytemancy_0]
└─$ echo -e '\x65\x65\x65' | nc xebec.cylabacademy.net 17808
⊹──────[ BYTEMANCY-0 ]──────⊹
☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐

Send me ASCII DECIMAL 101, 101, 101, side-by-side, no space.

☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐
⊹─────────────⟡─────────────⊹
==> academy{}
```

### flag_recovery: Get the flag (command 3)

We can get the flag with Python: Or with echo using the hexadecimal values: Or finally with echo using the ASCII-values, i.e. the letter e: For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/bytemancy_0]
└─$ echo 'eee' | nc xebec.cylabacademy.net 17808
⊹──────[ BYTEMANCY-0 ]──────⊹
☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐

Send me ASCII DECIMAL 101, 101, 101, side-by-side, no space.

☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐
⊹─────────────⟡─────────────⊹
==> academy{}
```

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/762

**Expected:** Level: Easy
Tags: General Skills, picoCTF 2026
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'syreal' Jones

Description:
Can you conjure the right bytes? The program's source code can be downloaded here.

Connect to the program with netcat:

$ nc chatelaine.cylabacademy.net 25484

Hints:
1. No copy-pasta, please - use Python!

### exploitation: Solution

This challenge is a continuation of the previous one. We start by checking out the Python source code: We are expected to send the ASCII decimal value 101 1751 times to get the flag. ASCII decimal 101 corresponds to a lower-case e:

```python
while(True):
  try:
    print('⊹──────[ BYTEMANCY-1 ]──────⊹')
    print("☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐")
    print()
    print('Send me ASCII DECIMAL 101 1751 times, side-by-side, no space.')
    print()
    print("☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐")
    print('⊹─────────────⟡─────────────⊹')
    user_input = input('==> ')
    if user_input == "\x65"*1751:
      print(open("./flag.txt", "r").read())
      break
    else:
      print("That wasn't it. I got: " + str(user_input))
      print()
      print()
      print()
  except Exception as e:
    print(e)
    break
```

### exploitation: Solution (command 2)

This challenge is a continuation of the previous one. We start by checking out the Python source code: We are expected to send the ASCII decimal value 101 1751 times to get the flag. ASCII decimal 101 corresponds to a lower-case e:

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/bytemancy_1]
└─$ python -c 'print(chr(101))'
e
```

### flag_recovery: Get the flag

With minor modifications to our Python command we can get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/bytemancy_1]
└─$ python -c 'print(chr(101) * 1751)' | nc chatelaine.cylabacademy.net 25484
⊹──────[ BYTEMANCY-1 ]──────⊹
☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐

Send me ASCII DECIMAL 101 1751 times, side-by-side, no space.

☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐☉⟊☽☈⟁⧋⟡☍⟐
⊹─────────────⟡─────────────⊹
==> academy{}
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2026/General_Skills/bytemancy_0.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/bytemancy_0.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/bytemancy_1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
