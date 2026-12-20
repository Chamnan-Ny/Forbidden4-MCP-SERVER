# Free Provola

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-70B68DECF5BAFBF7`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: pwn/pwn-free-provola/solution/writeup.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-free-provola/solution/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

We are given a menu‑driven “Provola review” program that lets users add, list, edit and delete provola reviews. Each review is stored in heap memory as a Provola structure:

## Concept

We are given a menu‑driven “Provola review” program that lets users add, list, edit and delete provola reviews. Each review is stored in heap memory as a Provola structure:

## Objective

Reproduce the documented solution for Free Provola and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Challenge Recap

## Tools

pwntools, gdb, file

## Phases

### analysis: 1. Challenge Recap

We are given a menu‑driven “Provola review” program that lets users add, list, edit and delete provola reviews. Each review is stored in heap memory as a Provola structure:

```c
typedef struct Provola {
    char name[64];      /* provola name                 */
    int  rating;        /* 1-10                         */
    char *review;       /* heap pointer to review text  */
    int  review_length; /* review size                  */
} Provola;
```

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `pwn/pwn-free-provola/solution/writeup.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-free-provola/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
