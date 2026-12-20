# The Cinder Engine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-27F1DCEE76A7D729`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: rev/The Cinder Engine/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/The%20Cinder%20Engine/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

The Cinder Engine 23rd June 2026 Prepared By: KailashS Challenge Author(s): KailashS Difficulty: Medium

## Concept

The Cinder Engine 23rd June 2026 Prepared By: KailashS Challenge Author(s): KailashS Difficulty: Medium

## Objective

Reproduce the documented solution for The Cinder Engine and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing an unknown instruction set from an emulator: encoding, opcode semantics, flags, memory model
- Building your own tooling: a disassembler and emulator for a custom architecture
- Recognising and lifting a block cipher out of firmware (S-box, linear layer, key schedule)
- Inverting a substitution-permutation network round by round

## Tools

strings, file, ghidra, radare2

## Phases

### analysis: Before we begin: a crash course for the brave

If you already reverse engineer in your sleep, skip ahead. If you do not, here are the only ideas you need, in plain language, and the rest of the writeup will keep pointing back here. A CPU is a very fast, very dumb clerk. It reads one tiny instruction at a time, does exactly what it says (add these two numbers, jump over there, load this byte), and moves on. It never gets bored and never improvises. The list of all the instructions a particular CPU understands, plus how those instructions are

Documented artifact:
0x41   = 0100 0001       (A)
  0x6B   = 0110 1011       (key)
  XOR    = 0010 1010   =   0x2A     (encrypted)

  0x2A ^ 0x6B = 0100 0001 = 0x41    (decrypt: XOR the same key back, A returns)

### analysis: First look

One file. No source, no server, no mercy. I did what anyone does and started poking it. Let me unpack that for the newcomers. file just asks "what kind of thing is this," and it tells me this is a 64-bit Linux executable. The word stripped is the first piece of bad news: it means the helpful labels (function names, variable names) have been sanded off, so my disassembler will show me sub_1234 instead of check_password. I am on my own for names. Next I ran strings, which dumps any human-readable

```bash
file cinder
cinder: ELF 64-bit LSB pie executable, x86-64, stripped
./cinder
(nothing)
printf 'AAAABBBBCCCCDDDDEEEEFFFFGGGGHHHH' | ./cinder
(still nothing)
```

**Expected:** show me sub_1234 instead of check_password.

### exploitation: Step 1: reverse the engine and recover the ISA

There is no shortcut for this part, so I read the dispatch switch one case at a time, the slow honest way. Every instruction is a 32-bit number stored little-endian (lowest byte first), and once I watched how the decoder chops it up, the layout fell out: So the top byte is the opcode (which operation), the next two nibbles pick destination and source registers (rd, rs), and the bottom 16 bits are an immediate value (a constant baked into the instruction). For the three-register math operations t

Documented artifact:
0x3A100048  =  0011 1010 0001 0000 0000 0000 0100 1000

opcode = value >> 24            = 0x3A          -> "LDI"
rd     = (value >> 20) & 0xF    = 0x1           -> R1
rs     = (value >> 16) & 0xF    = 0x0           -> R0 (unused here)
imm16  =  value & 0xFFFF        = 0x0048 = 72

**Expected:** bits:  31......24 23..20 19..16 15...............0
          [ opcode ] [ rd ] [ rs ] [     imm16      ]

### exploitation: Step 1: reverse the engine and recover the ISA (command 2)

There is no shortcut for this part, so I read the dispatch switch one case at a time, the slow honest way. Every instruction is a 32-bit number stored little-endian (lowest byte first), and once I watched how the decoder chops it up, the layout fell out: So the top byte is the opcode (which operation), the next two nibbles pick destination and source registers (rd, rs), and the bottom 16 bits are an immediate value (a constant baked into the instruction). For the three-register math operations t

Documented artifact:
NAMES = { 0x3A: "LDI", 0x52: "XOR", 0x7C: "ADD", 0xC6: "LDC", ... }

for pc in range(0, len(rom), 4):
    word   = read_4_bytes_little_endian(rom, pc)
    opcode = word >> 24
    rd     = (word >> 20) & 0xF
    rs     = (word >> 16) & 0xF
    imm    = word & 0xFFFF
    print(pc, NAMES[opcode], "R%d, R%d, %d" % (rd, rs, imm))

**Expected:** bits:  31......24 23..20 19..16 15...............0
          [ opcode ] [ rd ] [ rs ] [     imm16      ]

### analysis: Step 2: pop the hood on the firmware

I pointed my shiny new disassembler at the ROM and the program finally made sense. Here is the shape of it. First it reads 32 bytes from IN into a buffer in RAM, and quietly stashes a second copy of those same 32 bytes off to the side. (Hold that thought, the spare copy matters at the very end.) Then it enters a loop that runs eight times. Each lap through the loop does three things, and after staring at them I got a strong whiff of deja-vu: 1. A byte-for-byte table swap. For each of the 32 stat

Documented artifact:
state            =  [ 12, 34, 56, 78 ]
  after S-box swap =  [ 9A, 21, FE, 05 ]     (each byte replaced via the table)
  after mixing     =  [ 9A^21, 21^FE, FE^05, 05^9A ] = [ BB, DF, FB, 9F ]
  after add key    =  [ BB^k0, DF^k1, FB^k2, 9F^k3 ]

**Expected:** output byte is the XOR of some fixed handful of input bytes.

### analysis: Step 3: run the cipher in reverse

The saving grace is that the whole thing is a bijection (crash course, remember: perfectly reversible). One target goes in, exactly one vow comes out, no ambiguity and no second answer to worry about. And once I had done the disassembly, every piece I needed was right there in front of me. I just had to flip each step around. To reverse a cipher you reverse each of its steps in the opposite order, so I needed the inverse of all three ingredients: Inverse S-box. An S-box is a lookup table that ma

Documented artifact:
$ printf '' | ./cinder
<REDACTED_FLAG>

**Expected:** [ 1 1 | 1 0 ]      row0 ^= row1     [ 1 0 | 1 1 ]
  [ 0 1 | 0 1 ]   ----------------->  [ 0 1 | 0 1 ]
   matrix | I            (XOR)          I | inverse

### analysis: Piece 1: scavenge the cipher tables out of the binary

This collects the four ingredients. The S-box, keys, and target get scanned straight out of the ROM data. The mixing matrix gets transcribed from the disassembled XOR block (the part that forced all the architecture work) and inverted over GF(2). How do I find the S-box without knowing exactly where it lives? Easy trick: an S-box is a permutation of 0..255, meaning it contains every byte value exactly once. So I just slide a 256-byte window across the whole binary and grab the one stretch that h

Documented artifact:
blob = open(binary, "rb").read()
sbox = the 256-byte window that is a permutation of 0..255
rk   = the next 9 * 32 bytes        (round keys)
tgt  = the 32 bytes after that      (target)
linv = inverse of the 32x32 mixing matrix transcribed from the ROM disassembly

### analysis: Piece 2: build the inverses

Every forward step needs a backward twin. The S-box inverts by definition (map each output back to its input). The matrix inverts with the Gaussian elimination I described above. There is no separate shuffle step in this cipher, so the linear mixing is the entire between-S-box stage, with nothing hiding behind it.

Documented artifact:
sbox_inv[sbox[i]] = i             # flip the lookup table around
lin_inv = gauss_jordan_inverse(mixing_matrix_over_GF2)

**Expected:** output back to its input).

### analysis: Piece 3: run the network backwards

This walks the eight-round cipher in reverse to recover the single input that lands on the target. It is unique because the cipher is a bijection, so there is exactly one answer and no guessing. The round order (substitute, mix, add key) came straight off the lifted firmware in Step 2, and inverting it is just that same dance performed backwards with the inverse pieces.

Documented artifact:
s = tgt
for r in 8 down to 1:
    s = s XOR rk[r]      # undo add-round-key
    s = lin_inv(s)       # undo the mixing
    s = sbox_inv(s)      # undo the substitution
vow = s XOR rk[0]        # undo the initial whitening key

### analysis: Piece 4: let the engine speak

I hand the forged vow back to the real binary instead of trusting my own arithmetic. The flag should come from the engine, which conveniently doubles as a final sanity check that my entire reconstruction is correct down to the last byte. The engine reads the vow from standard input (that IN handler I recovered way back in Step 1) and prints the flag only for the true preimage. The solver never peeks at any flag file, because that would be cheating, and the stone would know.

**Expected:** run ./cinder, feed it the recovered vow on stdin, read the flag it prints

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `rev/The Cinder Engine/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/The%20Cinder%20Engine/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
