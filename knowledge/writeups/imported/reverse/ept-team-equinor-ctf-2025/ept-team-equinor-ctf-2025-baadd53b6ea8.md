# EPTBOY STRIKES BACK

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8CE467DAB8F3BD24`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/reversing/EPTBoy Strikes Back/ekho/readme.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/EPTBoy%20Strikes%20Back/ekho/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Public equinor ctf 2025 write-up for EPTBOY STRIKES BACK.

## Concept

Public equinor ctf 2025 write-up for EPTBOY STRIKES BACK.

## Objective

Reproduce the documented solution for EPTBOY STRIKES BACK and recover the flag.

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

**Expected:** .dw VAR_GAME1, VAR_GAME2, VAR_GAME3, VAR_GAME4, VAR_GAME5, VAR_GAME6, VAR_GAME7, VAR_GAME8, VAR_GAME9, VAR_GAME10, VAR_GAME11, VAR_GAME12, VAR_GAME13, VAR_GAME14, VAR_GAME15, VAR_GAME16, VAR_GAME17, VAR_GAME18, VAR_GAME19, VAR_GAME20, VAR_GAME21, VAR_GAME22, VAR_GAME23, VAR_GAME24, VAR_GAME25
        .asciz "Congratulations!\012Your flag is:\012%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c\012%c%c%c%c%c%c"

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
VM_RPN
            .R_REF      VAR_GAME1
            .R_REF      VAR_KEY1
            .R_OPERATOR .B_XOR
            .R_REF_SET  VAR_GAME1
            .R_STOP

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
KEY6 -> actor_39_interact.s -> 117
KEY7 -> actor_37_interact.s -> 106
KEY9 -> actor_42_interact.s -> 32
KEY11 -> trigger_3_interact.s -> 97
KEY12 -> actor_42_interact.s -> 32
KEY13 -> trigger_0_interact.s -> 112
KEY14 -> actor_ice_block_interact.s -> 114
KEY18 -> actor_chest_interact.s -> 115
KEY19 -> actor_sign_post_0_interact.s -> 99
KEY22 -> actor_42_interact.s -> 32
KEY23 -> actor_19_interact.s -> 103
KEY25 -> actor_43_interact.s -> 121

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
KEY8 -> trigger_15_interact.s -> VAR_KEY4
KEY10 -> trigger_15_interact.s -> VAR_KEY2
KEY15 -> trigger_15_interact.s -> VAR_KEY2
KEY16 -> trigger_15_interact.s -> VAR_KEY4
KEY17 -> actor_37_interact.s -> VAR_KEY7
KEY20 -> trigger_15_interact.s -> VAR_KEY3
KEY21 -> trigger_15_interact.s -> VAR_KEY4
KEY24 -> actor_ice_block_interact.s -> VAR_KEY14

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/reversing/EPTBoy Strikes Back/ekho/readme.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/EPTBoy%20Strikes%20Back/ekho/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
