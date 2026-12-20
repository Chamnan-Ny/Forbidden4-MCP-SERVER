# CAC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-772A5428218BC18E`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: pwn/pwn-cac/solution/writeup.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-cac/solution/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

cac is a heap pwn challenge. We are given a tiny *CAC Airlines* self-service terminal where we can add booking, complaints, etc. We have the following structs: Everything is driven by a 7-item menu: On start-up the binary gifts the user the absolute address of book_flight which defeats the PIE protection:

## Concept

cac is a heap pwn challenge. We are given a tiny *CAC Airlines* self-service terminal where we can add booking, complaints, etc. We have the following structs: Everything is driven by a 7-item menu: On start-up the binary gifts the user the absolute address of book_flight which defeats the PIE protection:

## Objective

Reproduce the documented solution for CAC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1 Challenge Recap
- 1 Challenge Recap (command 2)

## Tools

python, pwntools, gdb, checksec, file

## Phases

### analysis: 1  Challenge Recap

cac is a heap pwn challenge. We are given a tiny *CAC Airlines* self-service terminal where we can add booking, complaints, etc. We have the following structs: Everything is driven by a 7-item menu: On start-up the binary gifts the user the absolute address of book_flight which defeats the PIE protection:

```c
typedef struct {
    char* name;         /* Your name           */ 
    char* reference;    /* Booking reference   */
    char* flight;       /* Flight number       */
    bool checked_in;    /* Is user checked in  */
} Booking;

typedef struct {
    Booking* related_booking;           /* Pointer to related booking      */
    char complaint[COMPLAINT_SIZE];     /* Actual complaint (256 bytes)    */
} Complaint;
```

### analysis: 1  Challenge Recap (command 2)

cac is a heap pwn challenge. We are given a tiny *CAC Airlines* self-service terminal where we can add booking, complaints, etc. We have the following structs: Everything is driven by a 7-item menu: On start-up the binary gifts the user the absolute address of book_flight which defeats the PIE protection:

```c
printf("As a welcome gift, you will receive a free pointer: %p\n", &book_flight);
```

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `pwn/pwn-cac/solution/writeup.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-cac/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
