# pound (Pwnable, 290pts, 20 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9287BD1EF64644C5`
> Repository: p4-team/ctf
> Original path: 2016-04-15-plaid-ctf/pwnable_pound/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-04-15-plaid-ctf/pwnable_pound/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 04 15 Plaid CTF
**Difficulty:** 

## Description

Public 2016 04 15 plaid ctf write-up for pound (Pwnable, 290pts, 20 solves).

## Concept

Public 2016 04 15 plaid ctf write-up for pound (Pwnable, 290pts, 20 solves).

## Objective

Reproduce the documented solution for pound (Pwnable, 290pts, 20 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
const int N=1024;

const int l1_len = L1;
const int l2_len = L2;

#define STATE_SIZE_LEN 512

struct global_s {
    int s1_citizens[l1_len];
    int s2_citizens[l2_len];
    char s1_name[STATE_SIZE_LEN]; // Name of state 1
    char s2_name[STATE_SIZE_LEN]; // Name of state 2
    char *announcement;
    int announcement_length;
    int secret;
} global;

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
int length_diff = L2 - L1;

## Source

- Repository: `p4-team/ctf`
- Path: `2016-04-15-plaid-ctf/pwnable_pound/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-04-15-plaid-ctf/pwnable_pound/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
