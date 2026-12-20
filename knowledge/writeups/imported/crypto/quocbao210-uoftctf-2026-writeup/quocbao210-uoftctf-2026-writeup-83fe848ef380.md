# Orca — Write up (179 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6FA3CB6B46340D47`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Crypto/Orca/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Crypto/Orca/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** UofTCTF
**Difficulty:** 

## Description

The server is hiding the flag by: Encrypting your_input || flag with AES-ECB (block cipher mode, 16-byte blocks). Adding a random prefix (p) before your input every query (but with a fixed length for the whole connection). Shuffling the ciphertext blocks with a secret permutation q. Only giving you one ciphertext block per query (you choose the output index). This looks like it should break the classic “ECB byte-at-a-time” attack, because: The random prefix scrambles alignment. The permutation hides block positions. You can’t see the whole ciphertext at once. But ECB has a fatal property: each 16-byte block is encrypted independently. If we can (1) force alignment and (2) learn which “output index” corresponds to which “real block”, then we can still recover the flag byte-by-byte.

## Concept

The server is hiding the flag by: Encrypting your_input || flag with AES-ECB (block cipher mode, 16-byte blocks). Adding a random prefix (p) before your input every query (but with a fixed length for the whole connection). Shuffling the ciphertext blocks with a secret permutation q. Only giving you one ciphertext block per query (you choose the output index). This looks like it should break the classic “ECB byte-at-a-time” attack, because: The random prefix scrambles alignment. The permutation hides block positions. You can’t see the whole ciphertext at once. But ECB has a fatal property: each 16-byte block is encrypted independently. If we can (1) force alignment and (2) learn which “output index” corresponds to which “real block”, then we can still recover the flag byte-by-byte.

## Objective

Reproduce the documented solution for Orca — Write up (179 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- AES and blocks
- ECB mode (why it’s weak)
- PKCS#7 padding (why there are 65 blocks)
- Understanding the server

## Tools

netcat, python

## Phases

### analysis: AES and blocks

AES is a block cipher: it encrypts data in fixed-size chunks (blocks). For AES the block size is always 16 bytes, no matter if the key is 128/192/256 bits. So any plaintext is split like: where each Pi is 16 bytes.

**Expected:** P0 | P1 | P2 | ...

### analysis: ECB mode (why it’s weak)

ECB mode encrypts each block *independently*: That means: Same plaintext block → same ciphertext block (for a fixed key). There is no IV and no “chaining” between blocks. This “same in, same out” property is exactly what we abuse.

Documented artifact:
Ci = AES_k(Pi)

### analysis: PKCS#7 padding (why there are 65 blocks)

AES needs a multiple of 16 bytes. PKCS#7 padding appends N bytes, each with value N. Example: if you need 3 bytes of padding, you append 03 03 03. In this challenge the server always builds m to be exactly 1024 bytes long, which is already a multiple of 16, so PKCS#7 adds a full extra block of 16 bytes of value 0x10. That’s why the ciphertext has:

Documented artifact:
1024 bytes / 16 = 64 blocks
+ 1 extra padding block
= 65 blocks total (idx 0..64)

### analysis: Understanding the server

From src/server.py: AES key k is random once per process and reused for all queries. Prefix length pl is fixed once per process: pl = random_byte % 97, so 0..96. Your input u is at most 256 bytes. Plaintext is built as: Then m is either truncated to 1024 bytes or padded out to 1024 bytes with random bytes. After that, PKCS#7 padding is applied and AES-ECB encrypts it. Finally: The ciphertext is split into 16-byte blocks. Blocks are permuted with a fixed secret permutation q. The server returns o

Documented artifact:
m = p || u || FLAG

**Expected:** returns out[idx] (one 16-byte block), base64-encoded.

### analysis: The oracle interface

Each line you send is: Example: 0:414141 sends u = b"AAA". idx must be in 0..64 (there are 65 blocks total).

Documented artifact:
:

### analysis: 1) ECB leaks equality

If two plaintext blocks are identical, their ciphertext blocks are identical: So if we can place many identical 16-byte plaintext blocks somewhere, the server’s output (even after permutation) will contain repeated 16-byte ciphertext blocks. Important detail: the server shuffles blocks, but a shuffle does not destroy equality — if you had 8 identical blocks before the shuffle, you still have 8 identical blocks after the shuffle.

**Expected:** AES_ECB(block) is deterministic for a fixed key

### analysis: 3) The permutation is fixed

Even though blocks are shuffled, the shuffle is the same for every query. So we can learn a mapping:

Documented artifact:
real_block_number -> output_idx_to_request

### analysis: Step 1 — Find the alignment padding (learn `pl mod 16`)

We want the start of our “controlled blocks” to land exactly on a 16-byte boundary. Let t be how many padding bytes we prepend to our input. We need: We can find t by brute forcing t = 0..15: 1. Build an input that contains 8 identical full blocks, e.g. b"Z" * (16*8). 2. Prepend b"P" * t. 3. Fill the rest up to 256 bytes with unique data (to avoid accidental repeats). 4. Query all 65 indices and count how many times each ciphertext block repeats. When the 8 identical plaintext blocks are aligned

Documented artifact:
(pl + t) % 16 == 0

**Expected:** p (random, length pl) + P...P (length t) ends exactly on a block boundary

### analysis: Step 2 — Learn which output index corresponds to which controlled block (undo the permutation)

Now that we can align, create a payload consisting of m distinct full blocks: Send: Because the prefix bytes are random each query, some output indices will change every time (blocks that include the random prefix). We ignore those by finding “stable indices”: Query each index twice with the same input. If the returned block is identical both times, that index is stable for this input. These “stable” indices include (at least) the ciphertext blocks that come entirely from our controlled blocks,

Documented artifact:
block_0 = 0x00 repeated 16 times
block_1 = 0x01 repeated 16 times
...
block_{m-1}

**Expected:** output indices will change every time (blocks that include the random prefix).

### analysis: Step 2 — Learn which output index corresponds to which controlled block (undo the permutation) (command 2)

Now that we can align, create a payload consisting of m distinct full blocks: Send: Because the prefix bytes are random each query, some output indices will change every time (blocks that include the random prefix). We ignore those by finding “stable indices”: Query each index twice with the same input. If the returned block is identical both times, that index is stable for this input. These “stable” indices include (at least) the ciphertext blocks that come entirely from our controlled blocks,

Documented artifact:
u = b"P"*t + block_0||block_1||...||block_{m-1}

**Expected:** output indices will change every time (blocks that include the random prefix).

### flag_recovery: Step 3 — Byte-at-a-time ECB recovery of the flag

After alignment, the plaintext looks like: Now we do the classic ECB oracle trick, but we request the right output index using the mapping from Step 2. To recover flag byte j: 1. Let k = j // 16 (which 16-byte block of the flag we are currently in). 2. Let pad2 = 15 - (j % 16) so the unknown byte lands at the end of a block. 3. Query the target ciphertext block for: Request output index block_to_outidx[k] and store that 16-byte ciphertext as C_target. 4. Build a dictionary by trying all candidat

Documented artifact:
u_target = b"P"*t + b"A"*pad2

**Expected:** [random prefix ...][alignment bytes P...P][your controlled bytes][FLAG...]
                                   ^ block boundary starts here

### flag_recovery: Step 3 — Byte-at-a-time ECB recovery of the flag (command 2)

After alignment, the plaintext looks like: Now we do the classic ECB oracle trick, but we request the right output index using the mapping from Step 2. To recover flag byte j: 1. Let k = j // 16 (which 16-byte block of the flag we are currently in). 2. Let pad2 = 15 - (j % 16) so the unknown byte lands at the end of a block. 3. Query the target ciphertext block for: Request output index block_to_outidx[k] and store that 16-byte ciphertext as C_target. 4. Build a dictionary by trying all candidat

Documented artifact:
u_try = b"P"*t + b"A"*pad2 + known_flag_prefix + bytes([b])

**Expected:** [random prefix ...][alignment bytes P...P][your controlled bytes][FLAG...]
                                   ^ block boundary starts here

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Crypto/Orca/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Crypto/Orca/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
