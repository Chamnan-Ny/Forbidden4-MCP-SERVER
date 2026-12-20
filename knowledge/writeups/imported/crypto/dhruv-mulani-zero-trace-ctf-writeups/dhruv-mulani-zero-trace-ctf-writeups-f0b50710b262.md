# Flash Dump — HackCTF (100 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E291614F6EAED9B`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Flash_dumb/WRITEUP.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Flash_dumb/WRITEUP.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

We pulled a raw region out of a field device's flash chip. It's clearly not plain text — looks scrambled — but there's a repeating rhythm to it, and the vendor isn't exactly famous for real cryptography. The on-call "break-glass" note is supposed to be in there. Read it. Flag format: <REDACTED_FLAG>"raw region ... flash chip" → the file is a firmware/config dump, no container/header. "looks scrambled" → it is obfuscated, not compressed/encrypted with real crypto. "repeating rhythm" → the obfuscation uses a repeating key / periodic pattern. "vendor isn't exactly famous for real cryptography" → think XOR / ADD / ROT, not AES. "break-glass note" → the plaintext will contain a readable note with the flag.

## Concept

Reproduce the documented solution for Flash Dump — HackCTF (100 pts) and recover the flag.

## Objective

Reproduce the documented solution for Flash Dump — HackCTF (100 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 7/9 snippets parsed; none executed.

## Indicators

- 2. Initial Recon — What the File Actually Looks Like
- 2. Initial Recon — What the File Actually Looks Like (command 2)
- 3. First Guess: Single-Byte XOR (Failed)
- 3. First Guess: Single-Byte XOR (Failed) (command 2)

## Tools

python, file

## Phases

### recon: 2. Initial Recon — What the File Actually Looks Like

Immediate observations: 193 bytes — tiny. The whole plaintext is probably the note itself, or the note is a large region of it. Values are mostly high (0x80–0xEC), with only three bytes below 0x80: 0x79, 0x7c, 0x6d. Lots of repeated bytes (0xd7, 0xd8, 0xdd, 0xd4, 0xc9, 0xcc), which is consistent with a low-entropy plaintext (English/ASCII) under a simple cipher. The very first useful measurement: 0xEC - 0x6D = 0x7F = 127. The entire ciphertext lives inside a 128-wide contiguous window. For 193 e

```bash
ls -la
-rw-r--r-- 1 boss boss 193 flash.bin

od -A x -t x1z flash.bin
000000 b1 c1 b2 bc bb b3 bc 92 c7 dd d6 d4 8f b2 93 e0  >.......................y...................m.................m..................................|............................y................................................|............m...y<
```

### recon: 2. Initial Recon — What the File Actually Looks Like (command 2)

Immediate observations: 193 bytes — tiny. The whole plaintext is probably the note itself, or the note is a large region of it. Values are mostly high (0x80–0xEC), with only three bytes below 0x80: 0x79, 0x7c, 0x6d. Lots of repeated bytes (0xd7, 0xd8, 0xdd, 0xd4, 0xc9, 0xcc), which is consistent with a low-entropy plaintext (English/ASCII) under a simple cipher. The very first useful measurement: 0xEC - 0x6D = 0x7F = 127. The entire ciphertext lives inside a 128-wide contiguous window. For 193 e

```python
>>> data = open('flash.bin','rb').read()
>>> len(data), min(data), max(data)
(193, 0x6d, 0xec)
```

### analysis: 3. First Guess: Single-Byte XOR (Failed)

Because "not famous for real cryptography" screams XOR, the first attempt was a single-byte XOR brute force, looking for the known flag prefix <REDACTED_FLAG>'t: a single-byte XOR of ASCII text would keep the high bit constant (all 0x00–0x7F or all 0x80–0xFF). Our data had exactly three sub-0x80 bytes interspersed among high bytes, and a 128-w

```python
for k in range(256):
    pt = bytes(b ^ k for b in data)
    if b'HackCTF' in pt or b'hackctf' in pt.lower():
        print(hex(k), pt)
```

### analysis: 3. First Guess: Single-Byte XOR (Failed) (command 2)

Because "not famous for real cryptography" screams XOR, the first attempt was a single-byte XOR brute force, looking for the known flag prefix <REDACTED_FLAG>'t: a single-byte XOR of ASCII text would keep the high bit constant (all 0x00–0x7F or all 0x80–0xFF). Our data had exactly three sub-0x80 bytes interspersed among high bytes, and a 128-w

```python
for k in range(256):
    pt = bytes(b ^ k for b in data)
    print(k, sum(32 <= c < 127 for c in pt))
```

### analysis: 4.1 Byte-level autocorrelation

For a repeating-key XOR with period L, we have so at a multiple of the key length the "difference sequence" should look like plaintext-vs-plaintext, i.e. low entropy / many small values. We computed, for each shift s, the fraction of C[i] ^ C[i+s] bytes below 0x20: Result: shift 6 had the strongest signal (~48% small values), followed by 12, 18, 24 — all multiples of 6.

Documented artifact:
C[i] ^ C[i+L] = P[i] ^ P[i+L]

### analysis: 4.1 Byte-level autocorrelation (command 2)

For a repeating-key XOR with period L, we have so at a multiple of the key length the "difference sequence" should look like plaintext-vs-plaintext, i.e. low entropy / many small values. We computed, for each shift s, the fraction of C[i] ^ C[i+s] bytes below 0x20: Result: shift 6 had the strongest signal (~48% small values), followed by 12, 18, 24 — all multiples of 6.

```python
for s in range(1, 65):
    xs = bytes(data[i] ^ data[i+s] for i in range(len(data)-s))
    print(s, sum(x < 0x20 for x in xs) / len(xs))
```

### analysis: 4.2 Bit-level autocorrelation (more sensitive)

Treating the file as a 1544-bit stream and measuring bit agreement at every bit shift: Top peaks: Every high peak is a multiple of 8 bits, and the strongest is 48 bits = 6 bytes. Conclusion so far: the periodic structure has period 6 bytes.

```python
bits = [(b >> (7-k)) & 1 for b in data for k in range(8)]
for s in range(1, 400):
    agree = sum(bits[i] == bits[i+s] for i in range(len(bits)-s)) / (len(bits)-s)
```

### analysis: 4.3 The printability trap

With a 6-byte repeating XOR, each of the 6 columns should be plaintext ^ constant. If the plaintext were all printable ASCII, then for each column there must exist a key byte k such that every byte in that column decrypts to printable. We tested exactly that: No L up to 24 worked. (We later pushed to 128 — still nothing.) At the time this was confusing and led us down several wrong paths. The correct interpretation, in hindsight: 1. The cipher is not XOR, so the test was checking the wrong trans

```python
def pr(b): return 32 <= b < 127
for L in range(1, 25):
    ok = True
    for i in range(L):
        col = data[i::L]
        if not any(all(pr(b ^ k) for b in col) for k in range(256)):
            ok = False
    print(L, ok)
```

### analysis: 5.2 Bigram / quadgram hill-climbing over XOR keys

Built an English bigram/quadgram model from a local text corpus (/usr/share/doc/pcre2/pcre2.txt) and hill-climbed the key bytes for L = 2..16, with random restarts: Results were letter soup such as: This is the classic failure mode: with only 193 bytes and a key of length L, a per-column search has 256^L degrees of freedom and happily overfits. Long keys always "score better." The model was fine; the cipher hypothesis was wrong.

```python
# per-column local search maximising English log-likelihood
for i in range(L):
    for k in range(256):
        key[i] = k
        score = bigram_score(xor_decrypt(data, key))
```

### analysis: 5.2 Bigram / quadgram hill-climbing over XOR keys (command 2)

Built an English bigram/quadgram model from a local text corpus (/usr/share/doc/pcre2/pcre2.txt) and hill-climbed the key bytes for L = 2..16, with random restarts: Results were letter soup such as: This is the classic failure mode: with only 193 bytes and a key of length L, a per-column search has 256^L degrees of freedom and happily overfits. Long keys always "score better." The model was fine; the cipher hypothesis was wrong.

Documented artifact:
ddot8>0Y 1vmcRd,dieVÎoaxc ...

### analysis: 5.5 Common keys / magic constants

Brute-forced a list of "dumb vendor" keys with XOR, ADD and SUB: Nothing readable. (Ironically the real key is orchid — a vendor-ish word — but it was not on the list. Brute-forcing wordlists only helps if the word is in the list.)

**Expected:** flash, Flash, FLASH, dumb, DUMB, vendor, break-glass, breakglass,
break_glass, field, device, scada, siemens, moxa, HackCTF, hackctf,
DEADBEEF, CAFEBABE, AA55AA55, A5A5A5A5, 12345678, FFFFFFFF, 6D6D6D6D ...

### analysis: 6. The Turning Point — Look at the *Low* Bytes

Instead of filtering them out, we listed every byte < 0x80 with its position: Output: This is the "repeating rhythm" made literal: At each residue the low byte is always the same value and only occurs at residues 0, 1, 2. That is a much stronger regularity than anything we had seen.

```python
for i, b in enumerate(data):
    if b < 0x80:
        print(i, i % 6, hex(b))
```

**Expected:** Output: This is the "repeating rhythm" made literal: At each residue the low byte is always the same value and only occurs at residues 0, 1, 2.

## Lessons Learned

- P = C ^ K
- P = (C - K) mod 256 (additive)
- P = (C + K) mod 256
- P = ROL/ROR(C, n)
- P = C ^ P_prev / P = C - P_prev (differential)

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Flash_dumb/WRITEUP.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Flash_dumb/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
