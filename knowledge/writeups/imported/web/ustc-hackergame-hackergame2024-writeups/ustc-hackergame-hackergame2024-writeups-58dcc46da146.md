# 喜欢做签到的 CTFer 你们好呀

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5AF87213EA3723E0`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Momoko-Ayase/problems/nailong.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Momoko-Ayase/problems/nailong.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for 喜欢做签到的 CTFer 你们好呀.

## Concept

Reproduce the documented solution for 喜欢做签到的 CTFer 你们好呀 and recover the flag.

## Objective

Reproduce the documented solution for 喜欢做签到的 CTFer 你们好呀 and recover the flag.

## Prerequisites

- 1. you must come from USTC; 2. you must be interested in security!

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
ctfer@ustc-nebula:$ ~ env
PWD=<REDACTED_SECRET>
ARCH=loong-arch
NAME=Nebula-Dedicated-High-Performance-Workstation
OS=NixOS❄️
FLAG=<REDACTED_FLAG>
REQUIREMENTS=1. you must come from USTC; 2. you must be interested in security!
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
ctfer@ustc-nebula:$ ~ ls
Awards
Members
Welcome-to-USTC-Nebula-s-Homepage/
and-We-are-Waiting-for-U/
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
ctfer@ustc-nebula:$ ~ ls Welcome-to-USTC-Nebula-s-Homepage/
Awards
Members
Welcome-to-USTC-Nebula-s-Homepage/
and-We-are-Waiting-for-U/

ctfer@ustc-nebula:$ ~ ls and-We-are-Waiting-for-U/
.flag
.oh-you-found-it/
Awards
Members
Welcome-to-USTC-Nebula-s-Homepage/
and-We-are-Waiting-for-U/
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
ctfer@ustc-nebula:$ ~ cat .flag
<REDACTED_FLAG>
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Momoko-Ayase/problems/nailong.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Momoko-Ayase/problems/nailong.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
