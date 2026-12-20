# Piet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E6540B56B5EEE4B2`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: pwn/piet/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/piet/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `ret2libc`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

The binary is an implementation of Piet, an esoteric programming language. See https://www.dangermouse.net/esoteric/piet.html for a summary. Here is the stack memory layout at interpret_program. Each row is 4 u32s: use a ROP chain of only libc addresses: (ret; gadget) (pop rdi; ret; gadget) (/bin/sh) (system) Since we're going to need a libc address, we'll first call op_up until the top of the stack is right after the first libc address, which is the return address from main to libc: If the Piet stack used u64 values, then we could do this to push (ret; gadget) onto the Piet stack: op_dup # duplicates (return to libc) op_push( (return to libc) - (ret; gadget) ) op_sub However, the Piet stack

## Concept

The binary is an implementation of Piet, an esoteric programming language. See https://www.dangermouse.net/esoteric/piet.html for a summary. Here is the stack memory layout at interpret_program. Each row is 4 u32s: use a ROP chain of only libc addresses: (ret; gadget) (pop rdi; ret; gadget) (/bin/sh) (system) Since we're going to need a libc address, we'll first call op_up until the top of the stack is right after the first libc address, which is the return address from main to libc: If the Piet stack used u64 values, then we could do this to push (ret; gadget) onto the Piet stack: op_dup # duplicates (return to libc) op_push( (return to libc) - (ret; gadget) ) op_sub However, the Piet stack

## Objective

Reproduce the documented solution for Piet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author: kyc
- Author: kyc (command 2)
- Author: kyc (command 3)

## Phases

### analysis: Author: kyc

The binary is an implementation of Piet, an esoteric programming language. See https://www.dangermouse.net/esoteric/piet.html for a summary. Here is the stack memory layout at interpret_program. Each row is 4 u32s: use a ROP chain of only libc addresses: (ret; gadget) (pop rdi; ret; gadget) (/bin/sh) (system) Since we're going to need a libc address, we'll first call op_up until the top of the stack is right after the first libc address, which is the return address from main to libc: If the Piet

Documented artifact:
#################################################################################
rbp-0x430  # &stack                                # stack_depth       # CC                # -+
           #################################################################################  |
rbp-0x420  # DP                # row               # col               # 0                 #  |
           #################################################################################  |
rbp-0x410  # stack[0]          # stack[1]          # stack[2]          # stack[3]          #  |
           #################################################################################  |
rbp-0x400  # stack[4]          # stack[5]          # stack[6]          # stack[7]          #  |
           #################################################################################  |  interpret_program stack frame
           ...                                                                                |

**Expected:** return to libc) op_push( (return to libc) - (ret; gadget) ) op_sub However, the Piet stack uses u32 values, which makes this more tricky.

### analysis: Author: kyc (command 2)

The binary is an implementation of Piet, an esoteric programming language. See https://www.dangermouse.net/esoteric/piet.html for a summary. Here is the stack memory layout at interpret_program. Each row is 4 u32s: use a ROP chain of only libc addresses: (ret; gadget) (pop rdi; ret; gadget) (/bin/sh) (system) Since we're going to need a libc address, we'll first call op_up until the top of the stack is right after the first libc address, which is the return address from main to libc: If the Piet

Documented artifact:
#################################################################################
rbp-0x20   # stack[252]        # stack[253]        # stack[254]        # stack[255]        #
           #################################################################################
rbp-0x10   # stack[256]                            # stack[258]  (canary)                  #
           #################################################################################
rbp        # stack[260]  (prev rbp)                # stack[262]  (return to main)          #
           #################################################################################
rbp+0x10   # stack[264]                            # stack[266]                            #
           #################################################################################
rbp+0x20   # stack[268]                            # stack[270]  (return to libc)          #  <- current top of stack
           ######################

**Expected:** return to libc) op_push( (return to libc) - (ret; gadget) ) op_sub However, the Piet stack uses u32 values, which makes this more tricky.

### analysis: Author: kyc (command 3)

The binary is an implementation of Piet, an esoteric programming language. See https://www.dangermouse.net/esoteric/piet.html for a summary. Here is the stack memory layout at interpret_program. Each row is 4 u32s: use a ROP chain of only libc addresses: (ret; gadget) (pop rdi; ret; gadget) (/bin/sh) (system) Since we're going to need a libc address, we'll first call op_up until the top of the stack is right after the first libc address, which is the return address from main to libc: If the Piet

Documented artifact:
#################################################################################
rbp        # stack[260]  (prev rbp)                # stack[262]  (return to main)          #
           #################################################################################
rbp+0x10   # stack[264]                            # stack[266]                            #
           #################################################################################
rbp+0x20   # stack[268]                            # stack[270]  (return to libc)          #
           #################################################################################
rbp+0x30   # stack[272]  (ret; gadget)             # stack[274]  (pop rdi; ret; gadget)    #
           #################################################################################
rbp+0x40   # stack[276]  (/bin/sh)                 # stack[278]  (system)                  #  <- current top of stack
           ######################

**Expected:** return to libc) op_push( (return to libc) - (ret; gadget) ) op_sub However, the Piet stack uses u32 values, which makes this more tricky.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `pwn/piet/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/piet/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
