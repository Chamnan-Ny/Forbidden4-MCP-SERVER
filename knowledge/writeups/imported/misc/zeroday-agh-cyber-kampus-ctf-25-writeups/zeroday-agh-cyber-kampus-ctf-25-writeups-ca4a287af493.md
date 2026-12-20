# mov it 2 nothing ever happens

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51C0E78DAF47989C`
> Repository: ZeroDay-AGH/cyber-kampus-ctf-25-writeups
> Original path: mov_it_2_nothing_ever_happens/README.md
> Source: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/mov_it_2_nothing_ever_happens/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

1. strace shows 34 bytes read 2. time shows that correct guesses take longer or 3. brute-force character by character, measuring time taken for each guess and selecting the character with the longest time. multi threaded solver : solve_multi.py: flag: <REDACTED_FLAG>

## Concept

1. strace shows 34 bytes read 2. time shows that correct guesses take longer or 3. brute-force character by character, measuring time taken for each guess and selecting the character with the longest time. multi threaded solver : solve_multi.py: flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for mov it 2 nothing ever happens and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

strace

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
read(0, a
"a\n", 34)                      = 2

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
echo -n "z" | time ./chall
system 0:00.16
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
echo -n "a" | time ./chall
system 0:00.05
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
echo -n "zerodx" | time ./chall
system 0:00.57
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
echo -n "zeroda" | time ./chall
system 0:00.66
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
./solve_multi.py
workers: 40 | runs per char: 3
============================================================

[+] flag prefix: zeroday{

============================================================
position 8
============================================================
tested 40 chars in 2.8s
top 5 slowest:
  1. 's': 913.5ms <-- SELECTED
  2. '4': 818.2ms
  3. '7': 818.0ms
  4. 'v': 817.8ms
  5. '2': 817.4ms

current flag: zeroday{s
progress: 9/33 (2.8s total)

============================================================
position 9
============================================================
tested 40 chars in 3.1s
top 5 slowest:
  1. '0': 1012.4ms <-- SELECTED
  2. 'm': 940.2ms
  3. 'k': 927.8ms
  4. '7': 927.6ms
  5. '1': 927.3ms

current flag: zeroday{s0
progress: 10/33 (5.9s total)

[trunkated]

============================================================
position 32
============================================================
tested 40 chars in 9.3s
top 5 slowest:
  1. '}': 3327.4ms <-- SELECTED
  2. 'v': 3255.9ms
  3. 'w': 3254.7ms
  4. 'g': 3253.6ms
  5. 'k': 3251.8ms

current flag: <REDACTED_FLAG>
progress: 33/33 (156.8s total)

============================================================
flag: <REDACTED_FLAG>
total time: 156.8s (2.6min)
============================================================
```

## Source

- Repository: `ZeroDay-AGH/cyber-kampus-ctf-25-writeups`
- Path: `mov_it_2_nothing_ever_happens/README.md`
- Commit: `a16b35c70c9fa1661f2997019b57770b3cbf17f8`
- URL: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/mov_it_2_nothing_ever_happens/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
