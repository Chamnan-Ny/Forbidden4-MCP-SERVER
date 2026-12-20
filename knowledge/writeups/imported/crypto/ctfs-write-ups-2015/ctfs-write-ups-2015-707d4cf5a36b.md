# DEF CON Qualifier 2015: fuckup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCA08085AA47363E`
> Repository: ctfs/write-ups-2015
> Original path: defcon-qualifier-ctf-2015/pwnable/fuckup/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/defcon-qualifier-ctf-2015/pwnable/fuckup/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** DEF CON Qualifier CTF 2015
**Difficulty:** 

## Description

You get a binary with a bootleg implementation of in-process text-ASLR. The binary is PIC-compiled, and there's a function to re-randomize the text location. The re-randomization is done with page granularity and it changes text and stack locations. Initial menu: Upon choosing 2, you get App moved to new random location -- text and stack have been shifted and stack values rewritten to point to the new memory location. So from time to time, you get a segfault. Fun. Also probably not exploitable. Option 3 will give us the last random number (which determiens the current textbase) and re-randomize the text. This is useful for e.g. PRNG prediction. Option 4 is more interesting: This leaves multiple avenues of attack: Predict PRNG used to shift text around Partial overwrite of data on the stack, hoping to hit something juicy Work with VDSO All of these have been done by multiple teams in the

## Concept

You get a binary with a bootleg implementation of in-process text-ASLR. The binary is PIC-compiled, and there's a function to re-randomize the text location. The re-randomization is done with page granularity and it changes text and stack locations. Initial menu: Upon choosing 2, you get App moved to new random location -- text and stack have been shifted and stack values rewritten to point to the new memory location. So from time to time, you get a segfault. Fun. Also probably not exploitable. Option 3 will give us the last random number (which determiens the current textbase) and re-randomize the text. This is useful for e.g. PRNG prediction. Option 4 is more interesting: This leaves multiple avenues of attack: Predict PRNG used to shift text around Partial overwrite of data on the stack, hoping to hit something juicy Work with VDSO All of these have been done by multiple teams in the

## Objective

Reproduce the documented solution for DEF CON Qualifier 2015: fuckup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, z3

## Phases

### exploitation: Solution

Analysing the PRNG, we see it is a Well512 generator (obtained by googling the only magic number in the decompiled code) with some floating-point adjustments. These do not change the mechanics of the PRNG, only that the results are off by 1, and we have to adjust for that. We do not need to know what PRNG it is, though, since HexRays decompiles the code to something like this: Three key observations: We see part of the state (v8) as returned by choosing 3 in the main menu. The state function use

```python
def prng_gen_next():
    state = self.state
    idx = self.idx

    v5 = state[(idx + 15) & 0xF];
    v5 &= 0xffffffff;
    v6 = state[(idx + 13) & 0xF] ^ state[idx] ^ (state[idx] > 11);
    v7 &= 0xffffffff;
    v8 = ((v7 ^ v6) << 5) & 0xDA442D24 ^ v7 ^ v5 ^ (v5 << 2) ^ (v6 << 18) ^ (v7 << 28);
    v8 &= 0xffffffff;

    state[(idx + 10) & 0xF] = v7 ^ v6;
    state[(idx + 15) & 0xF] = v8;

    self.idx = (idx + 15) & 0xF;  # Subtract 1 modulo 16
    return v8
```

**Expected:** we see it is a Well512 generator (obtained by googling the only magic number in the decompiled code) with some floating-point adjustments.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `defcon-qualifier-ctf-2015/pwnable/fuckup/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/defcon-qualifier-ctf-2015/pwnable/fuckup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
