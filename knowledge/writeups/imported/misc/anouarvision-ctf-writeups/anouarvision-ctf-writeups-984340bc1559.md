# who are you 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E47C01248825B114`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/Girone_2026/2a_Giornata/Software/WhoAreYou2/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/2a_Giornata/Software/WhoAreYou2/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

OK, you're right — I wasn't careful declaring variables. This time I reordered everything neatly... Updated version of who_are_you. The program still asks for your name and checks if you're root, but variables have been rearranged.

## Concept

OK, you're right — I wasn't careful declaring variables. This time I reordered everything neatly... Updated version of who_are_you. The program still asks for your name and checks if you're root, but variables have been rearranged.

## Objective

Reproduce the documented solution for who are you 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Difference from v1
- Ret2win
- Ret2win (command 2)
- Script

## Tools

python, checksec, file

## Phases

### analysis: Difference from v1

From the disassembly we obtain the stack layout: In v1 the buffers were inverted: USER at buf+0x64, input at buf+0x00. This time: strcmp1: strcmp(input, "root") — input must be "root" strcmp2: strcmp(USER, "root") — the server USER is cybergame_contestant, not root The input overflow cannot overwrite USER because USER is located at a lower address than the input area. A different approach is required.

**Expected:** rbp-0xd0  →  USER   (buf+0x00, copied from getenv with strcpy)
rbp-0x6c  →  input  (buf+0x64, read by scanf("%s"))

### analysis: Ret2win

The exploit bypasses checks by overwriting the return address with the address of the flag-printing block (0x401214): Padding calculation: First strcmp issue: strcmp(input, "root") compares the whole input string. If the payload is rootAAA... the check fails. The trick is to place a null byte after root: scanf("%s") stops at whitespace (space, tab, newline) but not at null bytes, so the null byte is written into the buffer. strcmp stops at the null byte, so it sees only "root" and the comparison

Documented artifact:
input at rbp-0x6c
saved rbp at rbp
ret address at rbp+8

distance from input to ret = 0x6c + 8 = 116 bytes

**Expected:** 0x401214: puts("Hi, root! Here's your flag")
0x401223: getenv("FLAG") + puts

### analysis: Ret2win (command 2)

The exploit bypasses checks by overwriting the return address with the address of the flag-printing block (0x401214): Padding calculation: First strcmp issue: strcmp(input, "root") compares the whole input string. If the payload is rootAAA... the check fails. The trick is to place a null byte after root: scanf("%s") stops at whitespace (space, tab, newline) but not at null bytes, so the null byte is written into the buffer. strcmp stops at the null byte, so it sees only "root" and the comparison

```python
payload = b"root\x00" + padding + ret_addr
```

**Expected:** 0x401214: puts("Hi, root! Here's your flag")
0x401223: getenv("FLAG") + puts

### analysis: Script

The automation script is provided separately as who_are_you_2.py in the challenge folder. Run it with: The script connects to the server, builds the payload with the null byte and the overflow needed, and prints the output; the full source is available in who_are_you_2.py for inspection or modification. The message "Liar!" still appears because the second strcmp fails, but the ret2win makes the program jump to the flag-printing block at the final ret.

```bash
python3 who_are_you_2.py
```

**Expected:** output; the full source is available in who_are_you_2.

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/Girone_2026/2a_Giornata/Software/WhoAreYou2/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/2a_Giornata/Software/WhoAreYou2/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
