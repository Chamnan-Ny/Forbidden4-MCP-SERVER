# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92D39E771074E672`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: crypto/Ashbyte Arcade/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/crypto/Ashbyte%20Arcade/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Ashbyte Arcade ​ 23rd July 2026 ​ Prepared By: w3th4nds ​ Challenge Author(s): rasti ​ Difficulty: Medium ​ Classification: Official

## Concept

Ashbyte Arcade ​ 23rd July 2026 ​ Prepared By: w3th4nds ​ Challenge Author(s): rasti ​ Difficulty: Medium ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reading and reimplementing an unfamiliar block cipher from source.
- Recognizing AES building blocks (S-box, ShiftRows, MixColumns, Rijndael key schedule) inside custom code.
- Differential cryptanalysis fundamentals: difference distribution tables, truncated differentials.
- Constructing a chosen-plaintext oracle under format/checksum constraints.
- Scripting an interactive HTTP oracle with requests.

## Tools

curl, python, radare2, pycryptodome

## Phases

### analysis: The cartridge save format

Every save is 16 bytes, and require_state_format in app.py enforces all of it server-side before any encryption happens: TRACK and FLAGS are seals over almost every other byte, and LRC covers the whole record. Wiggling HP, SECTOR, X, Y, or SCORE for a differential attack breaks two or three checksums at once. The rune quartet (bytes 8-11) is the one place the designer left slack: the only constraint on it is RUNE_A ^ RUNE_B ^ RUNE_C ^ RUNE_D == 0xa7, and none of the runes feed TRACK or FLAGS. Tw

**Expected:** 0  SIG       fixed 0x4e
1  HP        1..9
2  SECTOR    9 required to win
3  X         18 required to win
4  Y         13 required to win
5  SCORE_LO
6  SCORE_MID
7  SCORE_HI  score >= 10,000,000 required to win
8  RUNE_A    0xc3 required to win
9  RUNE_B    0x7a required to win
10 RUNE_C    0xb0 required to win
11 RUNE_D    0xae required to win
12 TRACK     derived seal: sector*19 + x*7 + y*13 + score_lo mod 256
13 DEATHS    0..31 client crash counter
14 FLAGS     derived seal: hp + sector + x + y + track mod 256
15 LRC       XOR of bytes 0..14

### analysis: Step 1: Read the routes

/api/start mints a session (session_id, a fresh random 16-byte key, 16 lives). /api/death is the oracle described above. /api/load is the only place flag.txt is ever read.

```bash
grep -n '@app\.' app.py
168:@app.get("/")
172:@app.post("/api/start")
177:@app.post("/api/death")
214:@app.post("/api/load")
```

### analysis: Step 2: Read the cipher

crypto.py ships a 256-entry B table, its inverse IB, and an r_con table, then a class called SnowCipher with encrypt_block / decrypt_block. None of it is obfuscated. It reads like code meant to be read.

```bash
cat crypto.py
```

### analysis: Step 3: Confirm the tables are stock AES

In hex that's 63 7c 77 7b f2 6b 6f c5 and 52 09 6a d5 30 36 a5 38, byte for byte the Rijndael S-box and its inverse. r_con matches the standard Rijndael round-constant table too. SnowCipher is not a novel primitive. It is AES's own S-box, ShiftRows, MixColumns, and key schedule, wired up for two rounds instead of ten.

```bash
python3 -c "from crypto import B, IB; print(B[:8]); print(IB[:8])"
(99, 124, 119, 123, 242, 107, 111, 197)
(82, 9, 106, 213, 48, 54, 165, 56)
```

### analysis: `encrypt_block`

That is whitening plus two full SubBytes -> ShiftRows -> MixColumns -> AddRoundKey rounds, three round keys total (rk[0], rk[1], rk[2]), each derived from the session key by _ek, the same expansion routine real Rijndael uses. Unlike standard AES, the second round keeps MixColumns before the final key addition. There is no "skip MixColumns on the last round" special case, so rk[2] sits directly on top of ciphertext with only one MixColumns layer between it and the S-box output. That is the layer

```python
def encrypt_block(self, block):
    rk = _ek(self.KEY)
    s = b2m(block)
    s = self._ark(s, rk[0])
    s = self._sb(s); s = self._sr(s); s = self._mc(s)
    s = self._ark(s, rk[1])
    s = self._sb(s); s = self._sr(s); s = self._mc(s)
    s = self._ark(s, rk[2])
    return m2b(s)
```

**Expected:** output.

### analysis: Stage 1 — Chosen plaintext pairs that survive every checksum

r1 is a random, individually-balanced rune quartet. d is a random nonzero delta whose four bytes also XOR to zero, applied to r1 to get r2. Because d XORs to zero, r2 is balanced too, and since only bytes 8-11 moved, TRACK, FLAGS, and LRC are untouched. Both p1 and p2 pass require_state_format, and their difference alpha is nonzero in exactly the four rune bytes.

```python
def choose_plaintexts():
    while True:
        a, b, c = secrets.token_bytes(3)
        r1 = [a, b, c, RUNE_XOR ^ a ^ b ^ c]
        d = list(secrets.token_bytes(3))
        d.append(d[0] ^ d[1] ^ d[2])
        if 0 in d:
            continue
        r2 = tuple(r1[i] ^ d[i] for i in range(4))
        p1 = pack_state(runes=tuple(r1))
        p2 = pack_state(runes=r2)
        alpha = differential(p1, p2)
        if alpha[:8] == b"\x00" * 8 and alpha[12:] == b"\x00" * 4 and all(alpha[8:12]):
            assert p1[15] == p2[15]
            return p1, p2
```

### analysis: Stage 2 — The impossible-differential filter

DDT[alpha][beta] is the set of input byte values that realize input difference alpha and output difference beta. If that set is empty, beta is impossible for that alpha, a fact the S-box guarantees unconditionally, independent of any key. AddRoundKey(rk[0]) doesn't touch the difference (both plaintexts share the same key), so alpha hits the round-1 S-box unchanged. get_impossible_bytes_per_offset_by_alpha looks up, for each of the four active rune-row bytes, which output differences the S-box ca

```python
def generate_sbox_ddt():
    table = [None] * 256
    for i in range(256):
        for j in range(256):
            diff_input = i ^ j
            diff_output = SBOX[i] ^ SBOX[j]
            if table[diff_input] is None:
                table[diff_input] = [set() for _ in range(256)]
            table[diff_input][diff_output].update((i, j))
    return table
```

**Expected:** output difference beta.

### analysis: Stage 3 — Killing wrong last-round-key bytes

For every candidate value of a last-round-key byte, both ciphertexts get partially decrypted one round back. If the resulting difference at that offset falls inside the "impossible" set built in Stage 2, that candidate is provably wrong (the real key can never produce it) and gets dropped. Repeating with a fresh random pair each round keeps chipping at the survivor lists: Seven pairs, seven lives out of the sixteen available, bring the joint search space for the 16-byte last-round key down from

```python
for o in range(16):
    survivors = []
    for rk2_byte in round_key_candidates[o]:
        c_inv = [
            m2b(sub_bytes(inv_shift_rows(add_round_key(
                inv_mix_columns(b2m(c)),
                inv_mix_columns(b2m(bytes([rk2_byte]) * 16)),
            )), IB))
            for c in CT
        ]
        beta = differential(*c_inv)
        if beta[o] not in impossible_bytes_per_offset[o]:
            survivors.append(rk2_byte)
    round_key_candidates[o] = survivors
```

**Expected:** [+] pair_index = 1 | candidates per offset = [126, 134, 120, 130, 128, 126, 134, 128, 130, 118, 118, 128, 130, 132, 110, 122] | total = 3887607045523732248207871180800000
[+] pair_index = 2 | candidates per offset = [60, 64, 60, 68, 66, 63, 60, 66, 65, 60, 54, 66, 64, 64, 57, 61]                | total = 51066724147568435213107200000
[+] pair_index = 3 | candidates per offset = [35, 36, 30, 32, 35, 34, 24, 33, 38, 30, 32, 28, 33, 34, 34, 34]                | total = 1510349559130635632640000
[+] pair_index = 4 | candidates per offset = [18, 21, 13, 21, 16, 15, 13, 17, 20, 17, 12, 15, 23, 17, 18, 16]                | total = 37720603246749696000
[+] pair_index = 5 | candidates per offset = [12, 10, 5, 9, 8, 7, 9, 10, 10, 13, 6, 5, 12, 7, 7, 11]                        | total = 686529043200000
[+] pair_index = 6 | candidates per offset = [3, 5, 3, 4, 1, 5, 6, 5, 6, 7, 5, 3, 6, 4, 3, 9]                               | total = 11022480000
[+] pair_index = 7 | candidates per offset = [1, 3,

### exploitation: Stage 4 — Brute forcing the survivors and recovering the master key

candidate_round_key_to_master re-expresses the candidate bytes in the coordinate system the last AddRoundKey actually uses, then walks the key schedule backwards two rounds (recover_master_key, adapted from the standard Rijndael-inverse-key-schedule technique) to reconstruct the original 16-byte session key. Each surviving candidate is verified by re-encrypting the known plaintexts and comparing against the observed ciphertexts, so a false positive essentially can't survive verification against

```python
for candidate in itertools.product(*(round_key_candidates[i] for i in range(16))):
    test_key = candidate_round_key_to_master(candidate)
    cipher = SnowCipher(test_key)
    if any(cipher.encrypt_block(pt) != ct for pt, ct in zip(PT, CT)):
        continue
    print(f"[+] recovered key: {test_key.hex()}")
```

### exploitation: Stage 4 — Brute forcing the survivors and recovering the master key (command 2)

candidate_round_key_to_master re-expresses the candidate bytes in the coordinate system the last AddRoundKey actually uses, then walks the key schedule backwards two rounds (recover_master_key, adapted from the standard Rijndael-inverse-key-schedule technique) to reconstruct the original 16-byte session key. Each surviving candidate is verified by re-encrypting the known plaintexts and comparing against the observed ciphertexts, so a false positive essentially can't survive verification against

```bash
python3 solver.py 127.0.0.1:5000
[+] session = eca169ea28f056b2b8c0b15db401afdf
[+] pair_index = 1 | ... | total = 3887607045523732248207871180800000
...
[+] pair_index = 7 | ... | total = 145800
100%|██████████| 145800/145800 [00:08<00:00, 16800.34it/s]
[+] recovered key: 5bf656e54922e16a9b987e6ca9d44c5a
[+] forged.hex() = 'a3794da498955f521bbe5cc77ff769325dc3d39a3bd7f0a4068b35da6de1a873'
```

### analysis: Stage 5 — Forging the win and loading it

With the session key in hand, encrypting the winning save is trivial: it is the same SnowCipher used server-side, run locally. /api/load decrypts the forged ciphertext with the same key, require_state_format and is_winning_state both pass, and the response carries the flag.

```python
def winning_state():
    return pack_state(hp=5, sector=9, x=18, y=13, score=10_000_000,
                       runes=(0xC3, 0x7A, 0xB0, 0xAE), deaths=0)

cipher = SnowCipher(recovered_key)
forged = cipher.encrypt(winning_state())
requests.post(f"{URL}/api/load", json={"session_id": sid, "ciphertext": forged.hex()})
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `crypto/Ashbyte Arcade/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/crypto/Ashbyte%20Arcade/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
