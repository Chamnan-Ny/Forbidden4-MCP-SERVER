# piet2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B643A6C21A384A2A`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: pwn/piet2/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/piet2/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `ret2libc`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

In this second challenge, op_up and op_down have been removed. Also, op_in_c and op_nuh_uh immediately exit, so they can't be used to leak information about the state of the program (which is an alternative solution to the original challenge). And finally, even other commands cannot push above stack_depth = 256 or pop below stack_depth = 0, the bounds of the stack. Here is the stack memory layout at interpret_program. Each row is 4 u32s: The only known exploitable bug is that op_roll doesn't check that d < stack_depth. This means it is possible to roll the variables below the stack, which hold the state of the Piet program: However, the roll must be done carefully, to avoid causing an error:

## Concept

In this second challenge, op_up and op_down have been removed. Also, op_in_c and op_nuh_uh immediately exit, so they can't be used to leak information about the state of the program (which is an alternative solution to the original challenge). And finally, even other commands cannot push above stack_depth = 256 or pop below stack_depth = 0, the bounds of the stack. Here is the stack memory layout at interpret_program. Each row is 4 u32s: The only known exploitable bug is that op_roll doesn't check that d < stack_depth. This means it is possible to roll the variables below the stack, which hold the state of the Piet program: However, the roll must be done carefully, to avoid causing an error:

## Objective

Reproduce the documented solution for piet2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author: kyc
- Author: kyc (command 2)
- Author: kyc (command 3)

## Phases

### analysis: Author: kyc

In this second challenge, op_up and op_down have been removed. Also, op_in_c and op_nuh_uh immediately exit, so they can't be used to leak information about the state of the program (which is an alternative solution to the original challenge). And finally, even other commands cannot push above stack_depth = 256 or pop below stack_depth = 0, the bounds of the stack. Here is the stack memory layout at interpret_program. Each row is 4 u32s: The only known exploitable bug is that op_roll doesn't che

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

**Expected:** return to main) values into the valid areas of the stack, so we can freely perform operations on them.

### analysis: Author: kyc (command 2)

In this second challenge, op_up and op_down have been removed. Also, op_in_c and op_nuh_uh immediately exit, so they can't be used to leak information about the state of the program (which is an alternative solution to the original challenge). And finally, even other commands cannot push above stack_depth = 256 or pop below stack_depth = 0, the bounds of the stack. Here is the stack memory layout at interpret_program. Each row is 4 u32s: The only known exploitable bug is that op_roll doesn't che

Documented artifact:
#################################################################################
rbp-0x430  # &stack                                # stack_depth = 0   # CC = 1            #
           #################################################################################
rbp-0x420  # DP = 2            # row = 1           # col = 0           # 266               #
           #################################################################################
rbp-0x410  # stack[0]          # stack[1]          # stack[2]          # stack[3]          #
           #################################################################################

**Expected:** return to main) values into the valid areas of the stack, so we can freely perform operations on them.

### analysis: Author: kyc (command 3)

In this second challenge, op_up and op_down have been removed. Also, op_in_c and op_nuh_uh immediately exit, so they can't be used to leak information about the state of the program (which is an alternative solution to the original challenge). And finally, even other commands cannot push above stack_depth = 256 or pop below stack_depth = 0, the bounds of the stack. Here is the stack memory layout at interpret_program. Each row is 4 u32s: The only known exploitable bug is that op_roll doesn't che

Documented artifact:
#################################################################################
rbp-0x430  # &stack                                # stack_depth = 266 # CC = 2            #
           #################################################################################
rbp-0x420  # DP = 1            # row = 2           # col = 1           # 0                 #
           #################################################################################
rbp-0x410  # stack[0]          # stack[1]          # stack[2]          # stack[3]          #
           #################################################################################
           ...
           #################################################################################
rbp-0x10   # stack[256]                            # stack[258]  (canary)                  #
           #################################################################################
rbp        # stack[260]  (prev rbp)

**Expected:** return to main) values into the valid areas of the stack, so we can freely perform operations on them.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `pwn/piet2/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/piet2/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
