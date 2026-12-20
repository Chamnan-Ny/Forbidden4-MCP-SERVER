# Bindery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55F9F3140B37F0BF`
> Repository: hax1ng/null-origin-ctf-2026
> Original path: crypto/bindery/README.md
> Source: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/crypto/bindery/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Somebody bound this collection by hand, and was careful about it. The slips were written before the work was finished. Bindery is stage 06-bindery of the Null Origin crypto chain. The stage ships: slips.txt contains four very convincing Null0rigin{...} strings. They are bait — and since verify locks after three genuine wrong answers, blindly testing them is exactly the trap. The real flag lives, encrypted, inside index.sealed.

## Concept

Reproduce the documented solution for Bindery and recover the flag.

## Objective

Reproduce the documented solution for Bindery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The Vulnerability / Core Concept
- Exploitation

## Tools

python, strings, file

## Phases

### analysis: Initial Analysis

The 38 MB index.sealed is high-entropy — strings, grep, and entropy checks all get nothing. The thing that actually tells you how it was built is bindery.o, an unlinked, not-stripped ELF object: Because it isn't stripped, the symbols hand you the design. Four tiny helpers just return constants, and those constants are the whole spec: A trit is a base-3 digit (0, 1, 2). The verifier's wrong-answer jab — *"Three symbols. You only ever looked for two"* — is pointing straight at ternary. The record

```bash
file bindery.o
bindery.o: ELF 64-bit LSB relocatable, x86-64, not stripped
```

**Expected:** 37,999,940 / 110 = 345,454 records

### analysis: The Vulnerability / Core Concept

Three things combine into a clean algebraic break: 1. The records carry "slack." bindery_entry packs 512 trits into one big integer (n = 3*n + trit) and writes it big-endian into 110 bytes. But 512 trits only need 512 * log2(3) ≈ 811.5 bits, while 110 bytes give 880 bits. The extra 68 bits are filler that make the dump look random. The useful value is just the residue modulo 3512, so unpacking is straightforward: 2. There's a known plaintext header. The first 28 trits of every record are overwri

```python
x = int.from_bytes(record, "big") % (3**512)
trits = [0] * 512
for i in range(511, -1, -1):
    x, trits[i] = divmod(x, 3)
```

**Expected:** 2011210100221222121110102010
...
s[n+121] = c0*s[n] + c1*s[n+1] + ... + c120*s[n+120]   (mod 3)
...
s[512*r + k] = ciphertext[r][k] - header[k]   (mod 3)

### exploitation: Exploitation

The full attack is in solve.py. The recovered recurrence taps (TAPS) and the header constant come from bindery.o. The flow is: 1. Unpack records mod 3512 to recover trits. 2. Express each future keystream trit as a GF(3) vector over the 121 unknowns. 3. Build equations from the known header of 5 records; solve mod 3 → initial state. 4. Roll the LFSR forward, subtract the keystream, regroup trits into bytes. The recovered 121-trit initial state is: Note: index.sealed (~38 MB) is the challenge's i

```bash
python3 solve.py   # needs index.sealed in the working directory
Recovered state: 2012101001100122122010021102101111000211122221120202000012...
THE LANTERN ARCHIVE -- index, paper I of VIII
...
The notice on paper I is three words: Wrong field. -- O.

stage 02 -- it died mid-sentence, and the tape kept running
```

**Expected:** 2012101001100122122010021102101111000211122221120202000012201110010212102211210210002002222120121100222110010120010220110

## Lessons Learned

- An unstripped object file is a gift. The symbol names and constant-return
- "Random-looking" ≠ random. The slack bits were padding; the real data was
- Linear + known-plaintext + no re-key = algebra. A non-resetting LFSR over
- Mind the decoys. slips.txt plus a lock-after-3 verifier is a deliberate

## Source

- Repository: `hax1ng/null-origin-ctf-2026`
- Path: `crypto/bindery/README.md`
- Commit: `57584281593077d9fa43d9607d8e3ee7b9d4030a`
- URL: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/crypto/bindery/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
