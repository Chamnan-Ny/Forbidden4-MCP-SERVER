# Polynonce

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7AFAA5B6C81361E`
> Repository: hax1ng/H7CTF-2026-Quals
> Original path: crypto/polynonce/README.md
> Source: https://github.com/hax1ng/H7CTF-2026-Quals/blob/11c87f49008811ada1377f547849bdf95be885d7/crypto/polynonce/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** H 7 CTF 2026 Quals
**Difficulty:** 

## Description

Aurum's treasury signer rubber-stamps transfers by the batch, day in and day out. The engineer who wired it up cut a corner to keep the queue moving, then quietly left the company. The corner he cut is still signing every approval. (Sub: "A stack of the signer's approvals is all you get. It is all you need.")* Author: abu

## Concept

Reproduce the documented solution for Polynonce and recover the flag.

## Objective

Reproduce the documented solution for Polynonce and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/4 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The nonce is a *recurrence*, not an index polynomial
- Turning the recurrence into a polynomial in `d
- Turning the recurrence into a polynomial in `d` (command 2)

## Tools

python, sage

## Phases

### analysis: Initial Analysis

The instance landing page offers two files: signatures.json and flag.enc. signatures.json holds: the secp256k1 public key (x, y), eight ECDSA signatures (r, s) over human-readable treasury messages (all under the same key), the sealing recipe for the flag: AES-256-GCM, key = SHA256(d_be32), iv = SHA256('Qx,Qy')[:12], flag.enc = ct ‖ tag16. ECDSA with s = k^{-1}(z + r·d) mod n means the nonce for each signature is — a degree-1 polynomial in the single unknown d. If the nonces are related by some

Documented artifact:
k_i(d) = s_i^{-1} (z_i + r_i·d)  mod n

### analysis: The nonce is a *recurrence*, not an index polynomial

The natural first guess — that k_i is a low-degree polynomial in the signature index i — is wrong, and chasing it is the main rabbit hole (see below). The real flaw, matching the original Polynonce research, is that the signer derives the next nonce from the previous nonce:

Documented artifact:
k_{i+1} = f(k_i)     for some fixed low-degree f over GF(n)

### analysis: Turning the recurrence into a polynomial in `d`

Suppose f is quadratic. Then for any run of transitions, each point (k_i, k_{i+1}) lies on a single quadratic curve y = c0 + c1·x + c2·x². Four such points are over-determined, so the 4×4 matrix with columns [1, k_i, k_i², k_{i+1}] must be singular — its determinant is zero. Now substitute the *linear-in-d* expressions k_i(d) into that determinant. The result is a univariate polynomial in d over GF(n) (degree 4 for the quadratic model). Factor it, and test each root by checking whether the impli

```python
for degree in range(1, 5):
    count = degree + 2
    rows = [[nonces[i]**j for j in range(degree + 1)] + [nonces[i+1]]
            for i in range(count)]
    determinant = matrix(R, rows).det()          # univariate poly in d
    for root, _ in determinant.roots():
        values = [F(k(root)) for k in nonces]
        recurrence = X.lagrange_polynomial([(values[i], values[i+1])
                                             for i in range(degree + 1)])
        if all(recurrence(values[i]) == values[i+1] for i in range(len(values)-1)):
            # root is the private key d
```

**Expected:** 76d51df7362256a847af9fa0a4a6d669887cc93f73a45576d81516535564cbd2

### analysis: Turning the recurrence into a polynomial in `d` (command 2)

Suppose f is quadratic. Then for any run of transitions, each point (k_i, k_{i+1}) lies on a single quadratic curve y = c0 + c1·x + c2·x². Four such points are over-determined, so the 4×4 matrix with columns [1, k_i, k_i², k_{i+1}] must be singular — its determinant is zero. Now substitute the *linear-in-d* expressions k_i(d) into that determinant. The result is a univariate polynomial in d over GF(n) (degree 4 for the quadratic model). Factor it, and test each root by checking whether the impli

```bash
scp recurrence_solve.sage signatures.json kracken:/tmp/
ssh kracken 'cd /tmp && sage-run recurrence_solve.sage'
```

**Expected:** 76d51df7362256a847af9fa0a4a6d669887cc93f73a45576d81516535564cbd2

### exploitation: Exploitation

decrypt.py closes the loop: it re-derives the public key from the recovered d to confirm the match, then reconstructs the AES-256-GCM key and IV exactly as the sealing recipe specifies and verifies the GCM tag before printing the flag:

```python
d = int(Path("private_key.txt").read_text().strip(), 16)
public = ec.derive_private_key(d, ec.SECP256K1()).public_key().public_numbers()
assert (public.x, public.y) == (int(data["pubkey"]["x"]), int(data["pubkey"]["y"]))

key = hashlib.sha256(d.to_bytes(32, "big")).digest()
iv  = hashlib.sha256((data["pubkey"]["x"] + "," + data["pubkey"]["y"]).encode()).digest()[:12]
blob = Path("flag.enc").read_bytes()
print(AES.new(key, AES.MODE_GCM, nonce=iv).decrypt_and_verify(blob[:-16], blob[-16:]).decode())
```

### exploitation: Exploitation (command 2)

decrypt.py closes the loop: it re-derives the public key from the recovered d to confirm the match, then reconstructs the AES-256-GCM key and IV exactly as the sealing recipe specifies and verifies the GCM tag before printing the flag:

```bash
python3 decrypt.py
<REDACTED_FLAG>
```

## Lessons Learned

- Any algebraic relationship between ECDSA nonces is fatal. Each nonce is linear in d, so a
- Polynonce specifically targets k_{i+1} = f(k_i): a singular determinant encodes "these points lie
- Distinguish *"polynomial in the index"* from *"polynomial recurrence in the previous value"* — they
- Reference implementation: Kudelski Security's

## Source

- Repository: `hax1ng/H7CTF-2026-Quals`
- Path: `crypto/polynonce/README.md`
- Commit: `11c87f49008811ada1377f547849bdf95be885d7`
- URL: https://github.com/hax1ng/H7CTF-2026-Quals/blob/11c87f49008811ada1377f547849bdf95be885d7/crypto/polynonce/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
