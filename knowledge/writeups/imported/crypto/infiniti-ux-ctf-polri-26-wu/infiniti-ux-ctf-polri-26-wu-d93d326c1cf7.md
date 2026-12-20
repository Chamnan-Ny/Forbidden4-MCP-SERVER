# coppersmith-curve ~ dari RSA broadcast sampe private key ECDSA kebuka

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E9C9AC667C97140`
> Repository: infiniti-ux/CTF-POLRI-26-WU
> Original path: Crypto/Coppersmith/README.md
> Source: https://github.com/infiniti-ux/CTF-POLRI-26-WU/blob/bfa515b01efc67fa360672f3224e59e9e0b7e952/Crypto/Coppersmith/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF POLRI 26 WU
**Difficulty:** 

## Description

Jadi tantangannya bilang: layanan "Zero-Trust Identity". Buat login admin harus sodorin tanda tangan ECDSA secp256k1 (r, s) yang valid atas pesan persis b"admin=true". Layanan cuma mau nandatanganin heartbeat miliknya sendiri. Selebihnya, masalah kita. Aksesnya: (di mesin gw nc nggak ada, jadi pake python socket sama aja.) Banner-nya: Judulnya "coppersmith-curve" tapi dari banner aja udah kebaca: RSA e=3 ke tiga replica + ECDSA. Ini bukan pure Coppersmith sih. Lebih ke Hastad + nonce leak. Naming is marketing I guess. Menu-nya: Option [4] yang paling berguna. Gw pencet itu duluan.

## Concept

Jadi tantangannya bilang: layanan "Zero-Trust Identity". Buat login admin harus sodorin tanda tangan ECDSA secp256k1 (r, s) yang valid atas pesan persis b"admin=true". Layanan cuma mau nandatanganin heartbeat miliknya sendiri. Selebihnya, masalah kita. Aksesnya: (di mesin gw nc nggak ada, jadi pake python socket sama aja.) Banner-nya: Judulnya "coppersmith-curve" tapi dari banner aja udah kebaca: RSA e=3 ke tiga replica + ECDSA. Ini bukan pure Coppersmith sih. Lebih ke Hastad + nonce leak. Naming is marketing I guess. Menu-nya: Option [4] yang paling berguna. Gw pencet itu duluan.

## Objective

Reproduce the documented solution for coppersmith-curve ~ dari RSA broadcast sampe private key ECDSA kebuka and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- awalnya: nc doang, menu aneh
- awalnya: nc doang, menu aneh (command 2)
- option [4]: spill PRNG + padding
- option [4]: spill PRNG + padding (command 2)

## Tools

netcat, python, radare2, pycryptodome

## Phases

### analysis: awalnya: nc doang, menu aneh

Jadi tantangannya bilang: layanan "Zero-Trust Identity". Buat login admin harus sodorin tanda tangan ECDSA secp256k1 (r, s) yang valid atas pesan persis b"admin=true". Layanan cuma mau nandatanganin heartbeat miliknya sendiri. Selebihnya, masalah kita. Aksesnya: (di mesin gw nc nggak ada, jadi pake python socket sama aja.) Banner-nya: Judulnya "coppersmith-curve" tapi dari banner aja udah kebaca: RSA e=3 ke tiga replica + ECDSA. Ini bukan pure Coppersmith sih. Lebih ke Hastad + nonce leak. Namin

```bash
nc {target_ip} 9008
```

**Expected:** [1] mirror seed to replicas   (prints N1,e,C1 / N2,e,C2 / N3,e,C3)
[2] leak heartbeat signature  (prints msg, r, s)
[3] admin login               (submit r, s over "admin=true")
[4] show pubkey Q + PRNG source
[5] quit

### analysis: awalnya: nc doang, menu aneh (command 2)

Jadi tantangannya bilang: layanan "Zero-Trust Identity". Buat login admin harus sodorin tanda tangan ECDSA secp256k1 (r, s) yang valid atas pesan persis b"admin=true". Layanan cuma mau nandatanganin heartbeat miliknya sendiri. Selebihnya, masalah kita. Aksesnya: (di mesin gw nc nggak ada, jadi pake python socket sama aja.) Banner-nya: Judulnya "coppersmith-curve" tapi dari banner aja udah kebaca: RSA e=3 ke tiga replica + ECDSA. Ini bukan pure Coppersmith sih. Lebih ke Hastad + nonce leak. Namin

Documented artifact:
=================================================================
  coppersmith-curve   (polriCTF 2026)   [ Zero-Trust Identity ]
  Authenticate as admin: present a valid secp256k1 ECDSA signature
  (r, s) over the exact message  b"admin=true".
  The service will sign its OWN heartbeat for you, and mirror your
  session seed to three identity replicas (RSA, e=3).
=================================================================

**Expected:** [1] mirror seed to replicas   (prints N1,e,C1 / N2,e,C2 / N3,e,C3)
[2] leak heartbeat signature  (prints msg, r, s)
[3] admin login               (submit r, s over "admin=true")
[4] show pubkey Q + PRNG source
[5] quit

### analysis: option [4]: spill PRNG + padding

Keluarannya kurang lebih gini: Ini gold. Challenge-nya nge-spill: 1. seed di-broadcast RSA e=3 ke 3 node, padding identik 2. heartbeat di menu [2] pake FIRST next_scalar() sebagai nonce k 3. format padding deterministic: prefix + seed 32 byte + suffix Jadi rantai attack-nya udah kebayang dari sini:

```text
Qx = ...
Qy = ...
# secp256k1 params are standard. Public key Q printed above.
# Nonce PRNG (seeded from the per-connection `seed`):
class NonceRNG:
    MASK = (1> 7)
        x ^= (x << 17) & MASK
        self.s = x & MASK
        return self.s
    def next_scalar(self):
        hi = self._step(); lo = self._step()
        return ((hi<<128)|lo) % N
# seed is RSA-broadcast (e=3) in menu [1]; the heartbeat signature in
# menu [2] uses the FIRST next_scalar() as its nonce k.
# RSA padding:  m = int( b"ZTRUST-IDENTITY-SEED-v1::" || seed(32B) ||
#                        b"\x00"*8 || (b"ZT")*80 )   -- identical per node.
```

### analysis: option [4]: spill PRNG + padding (command 2)

Keluarannya kurang lebih gini: Ini gold. Challenge-nya nge-spill: 1. seed di-broadcast RSA e=3 ke 3 node, padding identik 2. heartbeat di menu [2] pake FIRST next_scalar() sebagai nonce k 3. format padding deterministic: prefix + seed 32 byte + suffix Jadi rantai attack-nya udah kebayang dari sini:

Documented artifact:
RSA e=3 broadcast → ambil seed → replay PRNG → dapet k
→ recover d dari (r,s,k,z) → forge sig admin=true → login

### analysis: step 1  Hastad broadcast (menu [1])

Menu [1] ngasih tiga pasang (N, e=3, C) dengan plainteks yang sama. Classic Hastad. Asalkan m³ < N1·N2·N3 (hampir pasti — m cuma ~1800 bit, modulus 2048-bit), CRT langsung ngasih m³ exact, trus integer cube root. Parse padding: Seed ketemu. Gampang. (Di run gw: m bitlen 1799, seed 32 byte clean.)

```python
def crt(rems, mods):
    M = 1
    for m in mods:
        M *= m
    x = 0
    for a, m in zip(rems, mods):
        Mi = M // m
        x += a * Mi * inverse(Mi, m)
    return x % M

def iroot(n, k=3):
    x = 1 = x:
            return x
        x = y

x = crt([C1, C2, C3], [N1, N2, N3])  # = m^3
m = iroot(x, 3)
assert m ** 3 == x
```

### analysis: step 1  Hastad broadcast (menu [1]) (command 2)

Menu [1] ngasih tiga pasang (N, e=3, C) dengan plainteks yang sama. Classic Hastad. Asalkan m³ < N1·N2·N3 (hampir pasti — m cuma ~1800 bit, modulus 2048-bit), CRT langsung ngasih m³ exact, trus integer cube root. Parse padding: Seed ketemu. Gampang. (Di run gw: m bitlen 1799, seed 32 byte clean.)

```python
prefix = b"ZTRUST-IDENTITY-SEED-v1::"
suffix = b"\x00" * 8 + b"ZT" * 80
raw = long_to_bytes(m, len(prefix) + 32 + len(suffix))
assert raw.startswith(prefix) and raw.endswith(suffix)
seed_bytes = raw[len(prefix):len(prefix) + 32]
seed = bytes_to_long(seed_bytes)
```

### analysis: step 2  replay PRNG, ambil k (menu [2])

PRNG-nya deterministic dari seed. Challenge bilang heartbeat pake scalar pertama. Jadi: Verify biar nggak malu: Match. Berarti k bener. Heartbeat messagenya:

```python
rng = NonceRNG(seed)
k = rng.next_scalar()
```

### analysis: step 2  replay PRNG, ambil k (menu [2]) (command 2)

PRNG-nya deterministic dari seed. Challenge bilang heartbeat pake scalar pertama. Jadi: Verify biar nggak malu: Match. Berarti k bener. Heartbeat messagenya:

```python
R = k * G   # G = secp256k1 generator
assert (R.x() % n) == r_heartbeat
```

### analysis: step 2  replay PRNG, ambil k (menu [2]) (command 3)

PRNG-nya deterministic dari seed. Challenge bilang heartbeat pake scalar pertama. Jadi: Verify biar nggak malu: Match. Berarti k bener. Heartbeat messagenya:

Documented artifact:
msg = ztrust-session-heartbeat
r = 
s =

### exploitation: step 3  recover private key d

ECDSA klasik: jadi: z = SHA256 dari message, diinterpretasi sebagai integer. Order secp256k1 256-bit, jadi full hash, nggak kepotong. Private key kebuka. Satu sesi, beres.

```python
z = bytes_to_long(sha256(b"ztrust-session-heartbeat").digest()) % n
d = (inverse(r, n) * (s * k - z)) % n

# cek ke pubkey dari menu [4]
assert (d * G).x() == Qx
assert (d * G).y() == Qy
```

**Expected:** s ≡ k⁻¹ (z + r·d)  (mod n)
...
d ≡ r⁻¹ (s·k − z)  (mod n)

### analysis: step 4  forge admin + login (menu [3])

Tinggal sign pesan yang diminta. k bebas asal valid: Submit di menu [3]: Dapet.

```python
msg = b"admin=true"
k2 = bytes_to_long(os.urandom(32)) % n
r2 = (k2 * G).x() % n
s2 = (inverse(k2, n) * (z_admin + r2 * d)) % n
```

### analysis: step 4  forge admin + login (menu [3]) (command 2)

Tinggal sign pesan yang diminta. k bebas asal valid: Submit di menu [3]: Dapet.

Documented artifact:
r> 
s> 
access granted. flag: <REDACTED_FLAG>

## Source

- Repository: `infiniti-ux/CTF-POLRI-26-WU`
- Path: `Crypto/Coppersmith/README.md`
- Commit: `bfa515b01efc67fa360672f3224e59e9e0b7e952`
- URL: https://github.com/infiniti-ux/CTF-POLRI-26-WU/blob/bfa515b01efc67fa360672f3224e59e9e0b7e952/Crypto/Coppersmith/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
