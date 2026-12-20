# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-99EBD84BEA1AF41C`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: rev/First Mark/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/First%20Mark/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

First Mark 4th June 2026 Prepared By: KailashS Challenge Author(s): KailashS Difficulty: Easy

## Concept

First Mark 4th June 2026 Prepared By: KailashS Challenge Author(s): KailashS Difficulty: Easy

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reading assembly for an unfamiliar architecture
- Willingness to look up an instruction encoding table
- Basic Python scripting

## Tools

netcat, python, objdump, strings, file, dig

## Phases

### analysis: First look

The challenge gives us one archive.

```bash
unzip rev_first_mark.zip
Archive:  rev_first_mark.zip
  inflating: first-mark.elf
file first-mark.elf
first-mark.elf: ELF 32-bit LSB executable, UCB RISC-V, soft-float ABI, version 1 (SYSV),
statically linked, stripped
```

**Expected:** $ llvm-readelf -S first-mark.elf
  [Nr] Name         Type      Address  Off    Size   ES Flg
  [ 1] .text        PROGBITS  20000000 001000 000178 00  AX
  [ 2] .rodata      PROGBITS  20000178 001178 0000bc 00   A
  [ 3] .bss         NOBITS    80000000 002000 000010 00  WA

### analysis: First look (command 2)

The challenge gives us one archive.

```bash
strings -n 8 first-mark.elf
the stone witnesses. it does not bargain. read the four marks or be cast out.
ACCEPTED: The First Mark was cut in steel.
 keep your steel
rv32i2p1_m2p0_zmmul1p0
```

**Expected:** $ llvm-readelf -S first-mark.elf
  [Nr] Name         Type      Address  Off    Size   ES Flg
  [ 1] .text        PROGBITS  20000000 001000 000178 00  AX
  [ 2] .rodata      PROGBITS  20000178 001178 0000bc 00   A
  [ 3] .bss         NOBITS    80000000 002000 000010 00  WA

### analysis: Disassembly

main prints the banner, calls verify with a pointer to the .bss buffer, and prints ACCEPTED, unconditionally, since verify also returns zero unconditionally. So verify does not report failure through its return value. Keep that in mind.

```bash
llvm-objdump -d -M no-aliases first-mark.elf
```

**Expected:** returns zero unconditionally.

### analysis: Disassembly (command 2)

main prints the banner, calls verify with a pointer to the .bss buffer, and prints ACCEPTED, unconditionally, since verify also returns zero unconditionally. So verify does not report failure through its return value. Keep that in mind.

```asm
200000d0: addi    sp, sp, -0x30
...
200000ec: addi    s0, a0, 0x0          ; s0 = input buffer
200000f0: addi    s1, zero, 0x0        ; s1 = i = 0
200000f4: addi    a2, zero, 0xa5       ; a2 = 0xA5                       ; .word 0x00B5050B
20000128: add     t0, s3, s1
2000012c: lbu     a1, 0x0(t0)          ; a1 = tableB[i]
20000130:                     ; .word 0x00B5150B
20000134:                     ; .word 0x00C5052B
20000138: addi    a2, a0, 0x0          ; a2 = a0                       ; .word 0x02D5002B
20000148: addi    s1, s1, 0x1
2000014c: addi    t0, zero, 0x10
20000150: blt     s1, t0, 0x20000110   ; 16 iterations
20000154: addi    a0, zero, 0x0        ; return 0, always
```

**Expected:** returns zero unconditionally.

### exploitation: Step 1: decode the encodings

Nothing about these words is secret; only their *meaning* is. Every RISC-V instruction packs its fields the same way, and the base opcode map in the unprivileged spec marks 0b0001011 (0x0B) and 0b0101011 (0x2B) as custom-0 and custom-1, space explicitly reserved for non-standard extensions. Both of our opcodes land there. The R-type layout is:

Documented artifact:
bits [6:0]   opcode
bits [11:7]  rd
bits [14:12] funct3
bits [19:15] rs1
bits [24:20] rs2
bits [31:25] funct7

### exploitation: Step 1: decode the encodings (command 2)

Nothing about these words is secret; only their *meaning* is. Every RISC-V instruction packs its fields the same way, and the base opcode map in the unprivileged spec marks 0b0001011 (0x0B) and 0b0101011 (0x2B) as custom-0 and custom-1, space explicitly reserved for non-standard extensions. Both of our opcodes land there. The R-type layout is:

```python
for w in (0x00B5050B, 0x00B5150B, 0x00C5052B, 0x02D5002B):
    print(f"<REDACTED_FLAG>  op=<REDACTED_FLAG>  f7={(w >> 25) & 0x7F}  f3={(w >> 12) & 7}  "
          f"rd=x{(w >> 7) & 31}  rs1=x{(w >> 15) & 31}  rs2=x{(w >> 20) & 31}")
```

### exploitation: Step 1: decode the encodings (command 3)

Nothing about these words is secret; only their *meaning* is. Every RISC-V instruction packs its fields the same way, and the base opcode map in the unprivileged spec marks 0b0001011 (0x0B) and 0b0101011 (0x2B) as custom-0 and custom-1, space explicitly reserved for non-standard extensions. Both of our opcodes land there. The R-type layout is:

Documented artifact:
0x00B5050B  op=0x0B  f7=0  f3=0  rd=x10  rs1=x10  rs2=x11      ->  a0 = F1(a0, a1)
0x00B5150B  op=0x0B  f7=0  f3=1  rd=x10  rs1=x10  rs2=x11      ->  a0 = F2(a0, a1)
0x00C5052B  op=0x2B  f7=0  f3=0  rd=x10  rs1=x10  rs2=x12      ->  a0 = F3(a0, a2)
0x02D5002B  op=0x2B  f7=1  f3=0  rd=x0   rs1=x10  rs2=x13      ->  F4(a0, a3), result discarded

### analysis: Step 2: read the skeleton off the visible code

Substituting the decoded operands back into the loop gives us the whole round with four holes in it: a2 is seeded once with 0xA5 and thereafter only ever assigned from a0 (addi a2, a0, 0x0 at 0x20000138). It is a running chain state: round *i* sees the output of round *i-1*. F4 is the last thing in the round, consumes tableC[i], and discards its result. Since verify returns zero unconditionally and main prints ACCEPTED unconditionally, F4 is the *only* mechanism by which a wrong input can be rej

Documented artifact:
state = 0xA5
for i in 0..15:
    b     = input[i]
    b     = F1(b, tableA[i] & 7)
    b     = F2(b, tableB[i])
    b     = F3(b, state)
    state = b
    F4(b, tableC[i])

**Expected:** gives us the whole round with four holes in it: a2 is seeded once with 0xA5 and thereafter only ever assigned from a0 (addi a2, a0, 0x0 at 0x20000138).

### analysis: Step 4: the first attempt, and what it tells us

Assume F1 = ror, F2 = GF(2^8) multiply mod 0x11B (the most common polynomial, worth trying first), and F3 = xor (the plain XOR the stone warns against), then invert: So we stop reasoning from the output and reason from the encoding instead, which is where the actual argument lives. F3 occupies a custom opcode even though RV32I already has xor a0, a0, a2, same size, same result. Spending reserved encoding space on a duplicate of a base instruction only makes sense if it is not a duplicate, and th

```python
state = 0xA5
for i in range(16):
    pre = tableC[i] ^ state
    state = tableC[i]
    out[i] = rol8(gf_mul(pre, gf_inv(tableB[i])), tableA[i])
```

**Expected:** c\......uh3.@...
63 5c 99 fb d8 d3 c1 ae 75 68 33 82 40 83 1f ad

### analysis: Step 5: widen the model and search

So we widen F3 to the form the stone gives: We now have three quantities in play, each with a small candidate set, and a 16-byte oracle to test against. Enumerate the lot: reduction polynomial: 30 (every irreducible degree-8 polynomial, no assumption about AES) rotate direction: 2 carry rule g: 17 whether g sees the old or the new chain state: 2 30 x 2 x 17 x 2 = 2040 hypotheses. Each one costs 16 rounds of arithmetic. The filter is simply whether all 16 recovered bytes fall inside a plausible f

Documented artifact:
out    = b XOR state XOR c
c      = g(b, state, c)          # stone says g = b & state, c starts at 0

### analysis: Step 5: widen the model and search (command 2)

So we widen F3 to the form the stone gives: We now have three quantities in play, each with a small candidate set, and a 16-byte oracle to test against. Enumerate the lot: reduction polynomial: 30 (every irreducible degree-8 polynomial, no assumption about AES) rotate direction: 2 carry rule g: 17 whether g sees the old or the new chain state: 2 30 x 2 x 17 x 2 = 2040 hypotheses. Each one costs 16 rounds of arithmetic. The filter is simply whether all 16 recovered bytes fall inside a plausible f

```python
CHARSET = set(b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
              b"0123456789_-{}!?.@#$%&*+")
CARRY_RULES = {
    "c' = 0                  (no hidden state)": lambda a, b, c: 0,
    "c' = a & b              (half-adder)":      lambda a, b, c: a & b,
    "c' = (a&b)|(a&c)|(b&c)  (full-adder)":      lambda a, b, c: (a&b) | (a&c) | (b&c),
    "c' = (a & b) << 1       (ripple carry)":    lambda a, b, c: (a & b) << 1,
    "c' = a | b":                                lambda a, b, c: a | b,
    "c' = a ^ b":                                lambda a, b, c: a ^ b,
    "c' = a + b":                                lambda a, b, c: a + b,
    ...
}
for poly in irreducible_deg8():                      # 30
    mul, inv = make_field(poly)
    for fwd_left in (False, True):                   # 2
        for name, rule in CARRY_RULES.items():       # 17
            for use_new_state in (False, True):      # 2
                s, c, out, ok = 0xA5, 0, bytearray(16), True
                for i in range(16):
                    pre = ST[i] ^ s ^ c
                    nc  = rule(pre, ST[i] if use_new_state else s, c) & 0xFF
                    ch  = rot(mul(pre, inv[MC[i]]), KS[i], not fwd_left)
                    if ch not in CHARSET:
                        ok = False; break
                    out[i] = ch; c = nc; s = ST[i]
                if ok:
                    print(poly, fwd_left, name, use_new_state, out.decode())
```

### analysis: Step 5: widen the model and search (command 3)

So we widen F3 to the form the stone gives: We now have three quantities in play, each with a small candidate set, and a 16-byte oracle to test against. Enumerate the lot: reduction polynomial: 30 (every irreducible degree-8 polynomial, no assumption about AES) rotate direction: 2 carry rule g: 17 whether g sees the old or the new chain state: 2 30 x 2 x 17 x 2 = 2040 hypotheses. Each one costs 16 rounds of arithmetic. The filter is simply whether all 16 recovered bytes fall inside a plausible f

Documented artifact:
polynomials tried : 30 (every irreducible degree-8 poly over GF(2))
hypotheses tested : 2040
survivors         : 1
  poly=0x11B  rotate=ror  c' = a & b  (half-adder)  carry-operand=old state  ->  <REDACTED_FLAG>

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `rev/First Mark/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/First%20Mark/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
