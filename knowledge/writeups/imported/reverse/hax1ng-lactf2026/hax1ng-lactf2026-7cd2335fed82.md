# LACTF-1986 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1CCC125C25D5CA91`
> Repository: hax1ng/LACTF2026
> Original path: rev/lactf_1986/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/rev/lactf_1986/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

We're given a file called CHALL.IMG - a floppy disk image. How retro! The challenge name "LACTF-1986" hints at something old-school, and sure enough, this is a DOS-era challenge. Let's extract what's on this floppy: A DOS executable from 1986! (Well, pretending to be from 1986.) Let's see what strings it contains: So it's a flag checker - we need to figure out what input makes it print "Indeed, that's the flag!"

## Concept

We're given a file called CHALL.IMG - a floppy disk image. How retro! The challenge name "LACTF-1986" hints at something old-school, and sure enough, this is a DOS-era challenge. Let's extract what's on this floppy: A DOS executable from 1986! (Well, pretending to be from 1986.) Let's see what strings it contains: So it's a flag checker - we need to figure out what input makes it print "Indeed, that's the flag!"

## Objective

Reproduce the documented solution for LACTF-1986 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First Look
- First Look (command 2)
- First Look (command 3)
- 2. Hash the Input

## Tools

python, strings, file, ghidra

## Phases

### analysis: First Look

We're given a file called CHALL.IMG - a floppy disk image. How retro! The challenge name "LACTF-1986" hints at something old-school, and sure enough, this is a DOS-era challenge. Let's extract what's on this floppy: A DOS executable from 1986! (Well, pretending to be from 1986.) Let's see what strings it contains: So it's a flag checker - we need to figure out what input makes it print "Indeed, that's the flag!"

```bash
file CHALL.IMG
CHALL.IMG: DOS/MBR boot sector, OEM-ID "IPRT 6.2", FAT (12 bit)
```

### analysis: First Look (command 2)

We're given a file called CHALL.IMG - a floppy disk image. How retro! The challenge name "LACTF-1986" hints at something old-school, and sure enough, this is a DOS-era challenge. Let's extract what's on this floppy: A DOS executable from 1986! (Well, pretending to be from 1986.) Let's see what strings it contains: So it's a flag checker - we need to figure out what input makes it print "Indeed, that's the flag!"

```bash
7z x CHALL.IMG -oextracted
ls extracted/
CHALL.EXE
```

### analysis: First Look (command 3)

We're given a file called CHALL.IMG - a floppy disk image. How retro! The challenge name "LACTF-1986" hints at something old-school, and sure enough, this is a DOS-era challenge. Let's extract what's on this floppy: A DOS executable from 1986! (Well, pretending to be from 1986.) Let's see what strings it contains: So it's a flag checker - we need to figure out what input makes it print "Indeed, that's the flag!"

```bash
strings CHALL.EXE
...
UCLA NetSec presents: LACTF '86 Flag Checker
Check your Flag:
Sorry, the flag must begin with "<REDACTED_FLAG>"
Sorry, that's not the flag.
Indeed, that's the flag!
0123456789abcdefghijklmnopqrstuvwxyz
...
```

### analysis: 2. Hash the Input

It computes a custom hash of the entire flag using this formula: This gives a 20-bit hash value (about 1 million possible values).

Documented artifact:
hash = 0
for each character c:
    hash = (hash * 67 + c) mod 2^20

### analysis: 3. Stream Cipher Check

Here's where it gets interesting. The program uses that hash to seed a Linear Feedback Shift Register (LFSR) - a simple pseudo-random number generator. The LFSR works like this: For each character in the flag, it: 1. Steps the LFSR to get a new state 2. XORs the flag character with the low byte of the LFSR state 3. Compares the result against a table of expected values stored in the binary If all comparisons pass, you win!

Documented artifact:
feedback_bit = (hash[bit 3] XOR hash[bit 0])
new_hash = (hash >> 1) | (feedback_bit << 19)

### analysis: Solving It

The key insight is that 20 bits = ~1 million possibilities. That's totally brute-forceable! The attack: 1. Extract the expected values from the binary (73 bytes at offset 0x2506) 2. Try every possible 20-bit hash value (0 to 2^20 - 1) 3. For each candidate hash: Generate the keystream using the LFSR XOR with expected values to get a candidate flag Check if it's printable ASCII Verify the hash of the candidate equals our starting hash After about a million iterations (takes a few seconds), we fin

```python
def hash_string(s):
    lo, hi = 0, 0
    for c in s:
        val = ((lo | (hi > 16) & 0x0F
    return lo, hi

def lfsr_step(lo, hi):
    val = lo | (hi > 3) ^ val) & 1
    new_val = (val >> 1) | (feedback > 16) & 0x0F

# Brute force all 2^20 possibilities
for init in range(1 > 16) & 0x0F

    # Generate keystream (step BEFORE using)
    keystream = []
    for _ in range(73):
        lo, hi = lfsr_step(lo, hi)
        keystream.append(lo & 0xFF)

    # Decrypt
    candidate = bytes([k ^ e for k, e in zip(keystream, expected)])

    # Check if printable
    if not all(32 > 16) & 0x0F):
        print(f"Found: {candidate.decode()}")
        break
```

### flag_recovery: Flag

The flag itself is a cheeky message: "easy enough to brute force but not easy enough just to brute force" And that perfectly describes this challenge - the 20-bit keyspace is small enough to brute force, but you still need to understand the self-referential hash constraint to solve it. You can't just blindly try inputs; you need to work backwards from the expected values.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- Old doesn't mean easy - 16-bit DOS code can be tricky to reverse, but the algorithms are often simpler 2.
- Look for the keyspace - 20 bits (~1M) is very brute-forceable; 32+ bits usually isn't 3.
- Self-referential checks are cool - The hash-of-plaintext-seeds-the-cipher trick is elegant 4.
- LFSRs are everywhere - They're a classic PRNG, worth recognizing the shift-and-XOR pattern Fun retro challenge!

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `rev/lactf_1986/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/rev/lactf_1986/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
