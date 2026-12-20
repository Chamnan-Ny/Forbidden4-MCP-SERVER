# RetroPwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-65FD5BDA77249781`
> Repository: p4-team/ctf
> Original path: 2022-01-29-insomnihack/retropwn/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2022-01-29-insomnihack/retropwn/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2022 01 29 Insomnihack
**Difficulty:** 

## Description

I's a quite simple game where you can move and shoot enemy, which also tries to shoot at you. Each enemy killed gains you current score amount of gold. You can also open shop and buy items for gold.

## Concept

I's a quite simple game where you can move and shoot enemy, which also tries to shoot at you. Each enemy killed gains you current score amount of gold. You can also open shop and buy items for gold.

## Objective

Reproduce the documented solution for RetroPwn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 2 - pwn
- Part 2 - pwn (command 2)
- Part 2 - pwn (command 3)

## Tools

ghidra

## Phases

### analysis: Part 2 - pwn

Long story short: we setup our score to be exactly 0xc3ca, which points into item_use_ptrs we prepare our gold for next steps to end with exactly E9, which will be JMP (HL) opcode we setup our shellcode at 0xc3ca by moving cursor to our shellcode and tossing X amount of items by doing that we can decrement any positive value (that is <= 0x7F), we can't point our cursor at negative values (or 0). call our shellcode by using item So here's how our shellcode worked without garbage opcodes: But to m

Documented artifact:
c3bf 87 57    addr    use_item_0
c3c1 02 58    addr    use_item_1
c3c3 81 58    addr    use_item_2
c3c5 00 59    addr    use_item_3
c3c7 7f 59    addr    use_item_4
c3c9 fe 59    addr    use_item_5   <= we point at byte 59 here
c3cb 7d 5a    addr    use_item_6
c3cd fc 5a    addr    use_item_7
c3cf 7b 5b    addr    use_item_8
c3d1 fa 5b    addr    use_item_9
c3d3 79 5c    addr    use_item_10
c3d5 51 56    addr    use_item_11
c3d7 ad 56    addr    use_item_12
c3d9 f2 56    addr    use_item_13
c3db 3a 57    addr    use_item_14

# gold
c3dd ?? ??    int16_t ??

# flag
6d82          ds      "INS(PLACEHOLDER!!!)"

### analysis: Part 2 - pwn (command 2)

Long story short: we setup our score to be exactly 0xc3ca, which points into item_use_ptrs we prepare our gold for next steps to end with exactly E9, which will be JMP (HL) opcode we setup our shellcode at 0xc3ca by moving cursor to our shellcode and tossing X amount of items by doing that we can decrement any positive value (that is <= 0x7F), we can't point our cursor at negative values (or 0). call our shellcode by using item So here's how our shellcode worked without garbage opcodes: But to m

Documented artifact:
LD E, 0x82
LD D, 0x6d
LD HL, 0x5711

# after jump
PUSH    DE
CALL    printf

### analysis: Part 2 - pwn (command 3)

Long story short: we setup our score to be exactly 0xc3ca, which points into item_use_ptrs we prepare our gold for next steps to end with exactly E9, which will be JMP (HL) opcode we setup our shellcode at 0xc3ca by moving cursor to our shellcode and tossing X amount of items by doing that we can decrement any positive value (that is  toss 27 => 0x3e    # LD A, imm
0x7d => toss 54 => 0x47    # load (lower bytes of flag string pointer shifted right by 1 byte) into A
                           # we do this because flag add ends with 0x82 which is negative

0x5a => toss 44 => 0x2e    # LD L, imm
0xfc =>         => 0xfc    # this operation is just a workaround for not being able to touch 0xfc

0x5a => toss 83 => 0x07    # RLC A
                           # shift A left (to fix the pointer to the flag)

0x7b => toss 28 => 0x5f    # LD E, A
                           # move lower bytes of flag pointer into E

0x5b => toss 29 => 0x3e    # LD A, 0xFA
0xfa =>         => 0xfa    # this operation is just a workaround for not being able to touch 0xfa

0x5b => toss 69 => 0x16    # LD D, imm
0x79 => toss 12 => 0x6d    # move higher bytes of flag pointer into D

0x5c => toss  1 => 0x5b    # LD E, E
                           # NOP

0x51 => toss  2 => 0x4f    # LD C, A
                           # NOP

0x56 => toss  4 => 0x52    # LD D, D
                           # NOP

0xad =>         => 0xad    # XOR L
                           # NOP

0x56 => toss  4 => 0x52    # LD D, C

## Source

- Repository: `p4-team/ctf`
- Path: `2022-01-29-insomnihack/retropwn/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2022-01-29-insomnihack/retropwn/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
