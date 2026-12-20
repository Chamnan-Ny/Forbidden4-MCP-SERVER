---
id: crypto-attack-matrix
name: Crypto attack matrix — RSA, XOR, hash extension, AES, PRNG, ECDSA
description: Pick the right local crypto attack from the parameters: RSA factoring/Wiener/common modulus/Hastad, repeating XOR, length extension, AES modes, LCG/MT19937, and nonce reuse.
category: crypto
triggers: [rsa, modulus, wiener, hastad, common modulus, xor, repeating key, length extension, hashpump, aes, ecb, cbc, lcg, mt19937, ecdsa, nonce reuse]
tools: []
requires: [attachment]
auto: true
trusted: true
priority: 95
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, challenge-john-the-ripper-cc5028]
references: [skill:crypto-category-overview, skill:challenge-john-the-ripper-cc5028]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [rsa_attack, xor_crack, hash_extend, aes_crypt, lcg_recover, mt19937_clone, ecdsa_nonce_reuse, classical_crack, decode_blob]
---
# Crypto attack matrix

Read the parameters first, then choose the attack. Do not start a lattice or
Sage solve until the cheap attacks fail.

## 1. RSA

```text
rsa_attack(n=..., e=..., c=...)
```

It tries supplied `p`/`q`/`phi`/`d`, small-exponent integer roots, Fermat,
Pollard p-1/rho, Wiener, common modulus (`n2`/`e2`/`c2`), and Håstad broadcast
(`broadcast_moduli` + `broadcast_ciphertexts`). Values accept `0x` hex.

Signals:

- `e=3` and short message → integer root.
- `p` and `q` close → Fermat.
- Huge `e`, small `d` → Wiener.
- Same `n`, two exponents → common modulus.
- Same message, many moduli → Håstad.
- Leaked `d` → `factor_from_d` inside `rsa_attack`.

If all fail, move to `run_solver` with SageMath/yafu; Coppersmith and partial-key
attacks need the sandbox.

## 2. XOR

```text
xor_crack(data=<hex>, encoding="hex")
xor_crack(data=..., key_lengths=[3])
```

Repeating-key XOR is ranked by Hamming distance and English frequency. For a
single-byte XOR, the built-in `crypto.xor_single` technique also works.

## 3. Hash length extension

```text
hash_extend(hash_type="sha256", message="user=guest", digest=<hex>,
            append="&admin=1", key_lengths=[8,16,32])
```

Use when the server checks `hash(secret || message)` and you have one valid
message/digest pair. Try every plausible secret length; each variant is a
different cookie value.

## 4. AES

```text
aes_crypt(data=<hex>, key=<hex>, iv=<hex>, mode="CBC", action="decrypt")
aes_crypt(data=<hex>)              # block analysis / ECB hint
```

ECB with repeated blocks → byte-at-a-time or cut-and-paste. CBC → bit flipping
when you control the IV/previous block, padding oracle when the error is
distinguishable. CTR → nonce reuse and crib dragging.

## 5. Classical

```text
classical_crack(text=..., cipher="auto")
classical_crack(text=..., cipher="vigenere", max_key=20)
```

Covers Caesar, affine, Vigenere (IC + column frequency), rail fence, Atbash,
and ROT47. Use `crypto.classical` for the quick Atbash/Morse/Bacon sweep.

## 6. PRNG

```text
lcg_recover(outputs=[...])
mt19937_clone(outputs=[624 values])
```

LCG: three consecutive outputs recover `m,a,c`; predict the next draws. MT19937:
624 consecutive `getrandbits(32)` values clone Python's `random` state. Map the
prediction through the challenge's own draw order (`randint`, `choice`, etc.).

## 7. ECDSA / DSA

```text
ecdsa_nonce_reuse(n=..., r=..., s1=..., z1=..., s2=..., z2=...)
ecdsa_nonce_reuse(n=..., r=..., s1=..., z1=..., k=...)
```

Reused nonce → `k=(z1-z2)/(s1-s2)`, then `d=(s1*k-z1)/r`. Known nonce → direct
`d`. Biased nonces need a lattice; use the solver sandbox.

## 8. Verify

Decrypt, decode, and check the flag shape. A plaintext that looks like ASCII is
not proof until it matches the challenge format or the service accepts it.
