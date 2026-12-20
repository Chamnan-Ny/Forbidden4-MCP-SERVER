# The 67th Line

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB20A95922B9984F`
> Repository: hax1ng/compfest-ctf-2026
> Original path: crypto/the-67th-line/README.md
> Source: https://github.com/hax1ng/compfest-ctf-2026/blob/aa0743c843bd72a77c79b2bfd77c1d32521d75bb/crypto/the-67th-line/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** is Instagram — the dot is legal there.
**Difficulty:** 

## Description

Old notes, short lines, and one sealed gate. Start from: @kuliah67.archive Flag format:  No files attached on CTFd — just a handle and a flag format. The whole challenge is a scavenger hunt that ends in a custom SPN (Substitution-Permutation Network) cipher.

## Concept

Reproduce the documented solution for The 67th Line and recover the flag.

## Objective

Reproduce the documented solution for The 67th Line and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 6/6 snippets parsed; none executed.

## Indicators

- Step 1 — Invert the output layer lookup tables
- Step 2 — Filter matrix indices using the dim-9 zero XOR distinguisher
- Step 3 — Recover the 8-bit XOR bytes from one known plaintext/ciphertext pair
- Step 4 — Assemble the key, verify, and unseal

## Tools

curl, python

## Phases

### analysis: Step 1 — Invert the output layer lookup tables

We precompute inverse lookup tables for all 4096 candidate matrices once, up front.

```python
def qinv_table() -> np.ndarray:
    t = np.zeros(256, dtype=np.uint8)
    for x in range(256):
        t[_q(x)] = x          # _q is bijective, so this is exact
    return t

def mat_inv_lookup(rows: list[int]) -> np.ndarray:
    fwd = np.zeros(256, dtype=np.uint8)
    for x in range(256):
        y = 0
        for i in range(8):
            y |= ((rows[i] & x).bit_count() & 1) << i
        fwd[x] = y
    inv = np.zeros(256, dtype=np.uint8)
    inv[fwd] = np.arange(256, dtype=np.uint8)   # invert by index assignment
    return inv
```

### analysis: Step 2 — Filter matrix indices using the dim-9 zero XOR distinguisher

After 2–3 dim-9 sets, typically one candidate survives per position. Additional sets break any remaining ties.

```python
for pos in range(N):
    surviving_idx = set(range(4096))
    for ct in cts:                         # each dim-9 set gives 512 ciphertexts
        col = ct[:, pos]                   # byte position across 512 texts
        nxt = set()
        for idx in surviving_idx:
            inv = invs[idx]
            v = inv[col]                   # apply candidate inverse matrix
            # XOR all 512 _q-inverted values — must be zero for correct matrix
            acc = np.bitwise_xor.reduce(QINV[v[:, None] ^ inv[None, :]], axis=0)
            if np.any(acc == 0):
                nxt.add(idx)
        surviving_idx = nxt
```

### exploitation: Step 3 — Recover the 8-bit XOR bytes from one known plaintext/ciphertext pair

Perform the documented Step 3 — Recover the 8-bit XOR bytes from one known plaintext/ciphertext pair step.

```python
key_wo_t = [(idx << 8) for idx in indices]   # build partial key (t=0)
# run one PT through the full SPN (round keys are fully determined)
st = bytes(pt)
for r in range(3):
    k = _round_key(key_wo_t, r)
    st = bytes(_g(a ^ b) for a, b in zip(st, k))
    st = _permute(st)
k3 = _round_key(key_wo_t, 3)
S = bytes(a ^ b for a, b in zip(st, k3))     # pre-output state

for i, idx in enumerate(indices):
    rows = matrix(idx)
    t = ct[i] ^ _apply(rows, _q(S[i]))        # one equation, one unknown
    ts.append(t)
```

### analysis: Step 4 — Assemble the key, verify, and unseal

open_sealed checks an HMAC-SHA256 tag, then decrypts with an HMAC-SHA256 keystream — so if the key is wrong by even one bit, you get an authentication error instead of garbage output. That makes the verification step trivial.

```python
key = [(idx << 8) | t for idx, t in zip(indices, ts)]
# Verify against a few known records:
verify(key, sets9)
# Open the sealed blob:
sealed = json.loads(Path("sealed.json").read_text())
pt = open_sealed(sealed, key)
```

**Expected:** output.

### flag_recovery: Step 5 — Build the flag

The 32 unsealed bytes are the raw 64-hex-char payload. The flag format appends a truncated SHA-256 checksum: Full solve in solve.py. Run it with chall.py, records.json, records.bin, and sealed.json in the same directory.

```python
hexpart = pt.hex()           # 64 lowercase hex characters
chk = hashlib.sha256(hexpart.encode()).hexdigest()[:16]
flag = f"_{chk}}}"
```

### analysis: Key Commands / Payloads

Perform the documented Key Commands / Payloads step.

```bash
# Decode the Bacon cipher (conceptual — done by hand/script)
# O = b, B = a, grouped into 5-bit blocks across post captions

# Follow the shortlink planted in the profile (resolves to a Google Drive folder
# hosting the sealed records archive)
curl -sI https://ristek.link/astergate | grep -i location
# → https://drive.google.com/drive/folders/  (the challenge archive)

# Run the solve
python3 solve.py
# [*] 74 sets loaded, 8 dim-9 sets
# [*] building 4096 inverse matrices
# [+] pos 0: matrix=3374
# [+] pos 1: matrix=3054
# ...
# [+] key words: ['32e8d', 'bee50', 'c0187', '9ae40', '55edd', 'f8201', 'efc0a', '4764a', '29817', 'd0466', 'b5803', 'caded']
# [+] encrypt_block matches records
# [+] unsealed: b'5e9e8bf77207eca9c6906e80a57aa0e426f18ab8825a7b0f656cfa5d888a81c9'
# [+] FLAG
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- OSINT-to-crypto pipelines are a real genre. The recon step (finding the handle, platform-hopping, decoding the message) is as much the challenge as the crypto. Don't skip it assuming someone else will find the files.
- Baconian cipher with extended alphabet. The standard 24-letter and 26-letter tables are common knowledge, but challenges can legitimately extend further by defining what comes after bbaab. Always read the caption hints — they will tell you.
- Higher-order differentials on bounded-degree ciphers. If a cipher's algebraic degree over its inputs is d, an affine subspace of dimension d+1 forces the XOR of all outputs to zero. Here degree ≤ 8, so dim-9 sets are the attack target. This is a well-documented technique — see the original Knudsen (
- The key split matters. The cipher uses a 20-bit key word per byte position, but only the top 12 bits determine the round keys and output matrix. The bottom 8 bits only appear in a final XOR. This split means the expensive part (recovering the matrix index, 4096 candidates) and the cheap part (recove
- HMAC authentication as a built-in oracle. The sealed blob uses hmac.compare_digest before decryption. A wrong key raises ValueError('authentication') immediately — no ambiguous garbage output. In a challenge context that's actually helpful: the moment you have the correct key, you know.

## Source

- Repository: `hax1ng/compfest-ctf-2026`
- Path: `crypto/the-67th-line/README.md`
- Commit: `aa0743c843bd72a77c79b2bfd77c1d32521d75bb`
- URL: https://github.com/hax1ng/compfest-ctf-2026/blob/aa0743c843bd72a77c79b2bfd77c1d32521d75bb/crypto/the-67th-line/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
