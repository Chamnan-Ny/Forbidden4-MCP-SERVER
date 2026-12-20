# Gym

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46F6024C36F72FE8`
> Repository: apoirrier/CTFs-writeups
> Original path: TJCTF2020/Reversing/Gym.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TJCTF2020/Reversing/Gym.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** TJCTF 2020
**Difficulty:** 

## Description

Let's decompile the binary with Ghidra. The program tells us its user is 0xd3 = 211 lbs, and needs to be exactly 180 lbs. To do this, we have 7 days to make the user lose weight. We may choose 4 activities: eat healthy push-ups run sleep. From analysing the program, there doesn't seem to be any kind of possible overflow or format string vulnerability to set the variable. So we'll have to play the game. However, it seems that we cannot win: by eating healthy we lose 4 lbs by doing push-ups we lose 1 lbs by running we lose 2 lbs by sleeping we lose 3 lbs. Best we can achieve is a difference of 4*7 = 28 lbs which is not enough as we need to lose 31 lbs.

## Concept

Reproduce the documented solution for Gym and recover the flag.

## Objective

Reproduce the documented solution for Gym and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution

## Tools

netcat, file, ghidra

## Phases

### exploitation: Solution

However, we spot a bug in the implementation: If we choose option 3, then we get both in the running and in the sleep function. So with this option we actually lose 5 lbs. This is enough to grab the flag. Flag:

```c
if (iVar1 == 3) {
    iVar1 = go_run((ulong)local_a8);
    local_ac = local_ac - iVar1;
}
else {
    if (iVar1 != 4) goto LAB_00100b5d;
}
iVar1 = go_sleep((ulong)local_a8);
local_ac = local_ac - iVar1;
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TJCTF2020/Reversing/Gym.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TJCTF2020/Reversing/Gym.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
