# K17 2026 - big-win (pwn, easy)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BFD51DAFCFDF4AF5`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/K17-CTF-2026/Pwn/k17ctf_2026_big_win.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/K17-CTF-2026/Pwn/k17ctf_2026_big_win.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Archive
**Difficulty:** 

## Description

Description: "i heard that 99% of gamblers walk away before winning big. i am the 99%." Connection: nc chal.secso.cc 4001 Files: bigchal.c Flag: <REDACTED_FLAG>

## Concept

OOB array write via loop-counter skip + aliased stack locals. The loop while (i != SLOTS) reads scanf("%d", &noob.numbers[i]). If accum == 67 exactly at i == 6, i increments twice (6->7->8) and the loop never exits (i != 7 forever) -> unlimited OOB writes. The OOB indices alias locals: numbers[9] == accum (rbp-0x08) numbers[10] == i (rbp-0x04) numbers[-1] == win (rbp-0x30)

## Objective

Reproduce the documented solution for K17 2026 - big-win (pwn, easy) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit
- Flag

## Tools

netcat

## Phases

### exploitation: Exploit

Key gotchas: accum += numbers[i] re-reads i after scanf, so the write to i changes which slot gets accumulated (at i=10 with new i=-2, it reads numbers[-2]=0). Remote stack printer labels are DECIMAL offsets; decode byte order carefully. No canary on remote; non-PIE binary.

**Expected:** [0]*6 + [67]   -> accum=67 at i=6, i skips to 8
[1]            -> i=8: accum=68, i -> 9
[0]            -> i=9: accum=0 (numbers[9]=accum), i -> 10
[-2]           -> i=10: i=-2 (numbers[10]=i), accum+=numbers[-2]=0, i -> -1
[0]            -> i=-1: win=0 (numbers[-1]=win), accum=0, i -> 0
[0]*7          -> i: 0..6 -> 7, loop exits, win() prints /flag

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- OOB index aliasing the loop counter = loop rewind primitive (negative indices
- SNAPSHOT stack dumps: verify label base (decimal vs hex) and endianness first.
- Probe unknown stack slots through the accum side-channel.

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/K17-CTF-2026/Pwn/k17ctf_2026_big_win.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/K17-CTF-2026/Pwn/k17ctf_2026_big_win.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
