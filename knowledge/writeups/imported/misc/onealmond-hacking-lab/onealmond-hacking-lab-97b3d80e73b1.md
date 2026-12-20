# little

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD043CF6C54FF050`
> Repository: onealmond/hacking-lab
> Original path: circlecitycon-2021/little/writeup.md
> Source: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/circlecitycon-2021/little/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Circlecitycon 2021
**Difficulty:** 

## Description

There were four entries in *obj.funcs*, select option 3 to enter the hidden one. In option 3, it requires *obj.modded* to be *0x14* to go on. *obj.modded* is increamented by one every time enter option 1, so selected option 1 for 20 times then option 3, it printed the flag.

## Concept

There were four entries in *obj.funcs*, select option 3 to enter the hidden one. In option 3, it requires *obj.modded* to be *0x14* to go on. *obj.modded* is increamented by one every time enter option 1, so selected option 1 for 20 times then option 3, it printed the flag.

## Objective

Reproduce the documented solution for little and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```asm
0x00401d38      8b052aa60c00   mov eax, dword [obj.modded] ; [0x4cc368:4]=20
0x00401d3e b    83f814         cmp eax, 0x14               ; rax
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `onealmond/hacking-lab`
- Path: `circlecitycon-2021/little/writeup.md`
- Commit: `631e615944add02db3c2afef47bf1de7171eb065`
- URL: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/circlecitycon-2021/little/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
