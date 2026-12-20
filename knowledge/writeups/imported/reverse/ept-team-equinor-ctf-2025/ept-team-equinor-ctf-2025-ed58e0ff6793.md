# EPTBOY

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C99F8E174A510A2F`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/reversing/EPTBoy/ekho/readme.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/EPTBoy/ekho/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Public equinor ctf 2025 write-up for EPTBOY.

## Concept

Public equinor ctf 2025 write-up for EPTBOY.

## Objective

Reproduce the documented solution for EPTBOY and recover the flag.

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

**Expected:** ; Input Script Attach
        VM_CONTEXT_PREPARE      1, ___bank_script_input_0, _script_input_0
        VM_INPUT_ATTACH         128, ^/(1 | .OVERRIDE_DEFAULT)/

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
; Switch Variable
        VM_SWITCH               VAR_CHEATCOUNTER, 2, 0
        .dw 1, 1$
        .dw 8, 2$

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
VM_RPN
  .R_REF VAR_CHEATCOUNTER
  .R_INT16 10
  .R_OPERATOR .EQ
VM_IF_CONST .NE, .ARG0, 0, 1$, 1
...

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** 1$:
    VM_SET_CONST VAR_INVINCIBLE, 1
...

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/reversing/EPTBoy/ekho/readme.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/EPTBoy/ekho/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
