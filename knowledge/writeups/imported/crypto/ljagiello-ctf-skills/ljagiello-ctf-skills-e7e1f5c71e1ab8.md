# CTF Crypto - RSA Attacks (Part 2: Specialized Techniques) - CRC32 Collision Oracle + RSA Homomorphic Signature Forgery (BSidesSF 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E541A5469BBA0439`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/rsa-attacks-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-pq-validation-bypass-bearcatctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(rsaos): Shell exposes RSA(foldhash(cmd)) as a "signature" where foldhash is a 10-byte digest built from a CRC-like, factorable fold. Privileged commands are blocked, but signatures for arbitrary strings are handed out. Pick a target privileged command whose fold value factors entirely into primes < 2^32. For each small factor f_i, use crchack to craft an innocuous command whose CRC32 equals f_i exactly, get its signature, and multiply them modulo N. RSA's multiplicativity means the product is the signature of the fold *product*, which is the target fold.

## Concept

(rsaos): Shell exposes RSA(foldhash(cmd)) as a "signature" where foldhash is a 10-byte digest built from a CRC-like, factorable fold. Privileged commands are blocked, but signatures for arbitrary strings are handed out. Pick a target privileged command whose fold value factors entirely into primes < 2^32. For each small factor f_i, use crchack to craft an innocuous command whose CRC32 equals f_i exactly, get its signature, and multiply them modulo N. RSA's multiplicativity means the product is the signature of the fold *product*, which is the target fold.

## Objective

Apply the documented Implicit Factoring via Shared LSB/MSB — Implicit Factoring (Implicit factoring) technique when a challenge shows the same pattern.

## Prerequisites

- Install: pip install roca-detect

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- (Pickme): Server validates user-submitted RSA key (checks n, e, d, p*q=n, e*d ≡ 1 mod phi), encrypts the flag, then tries test decryption. If decryption fails, leaks ciphertext in
- RSA p=q Validation Bypass (BearCatCTF 2026)
- (Kidd's Crypto): RSA with e=3, modulus composed of many small primes all ≡ 1 (mod 3). Since each p-1 is divisible by 3, gcd(e, phi(n)) = 3^k and the standard modular inverse d = e^
- RSA Cube Root CRT when gcd(e, phi) > 1 (BearCatCTF 2026)
- (Twisted Pair): Given RSA n and a leaked pair (re, rd) where re * rd ≡ 1 (mod k*phi(n)). The value re*rd - 1 is a multiple of phi(n), enabling probabilistic factoring.
- Factoring n from Multiple of phi(n) (BearCatCTF 2026)
- Signing oracle refuses to sign the target message m but will sign other values. Unpadded RSA is multiplicatively homomorphic: S(a) * S(b) mod n == S(a * b) mod n.
- RSA Signature Forgery via Multiplicative Homomorphism (MMA CTF 2015)
- When RSA primes are generated as p = kp * B + tp where B = product_of_small_primes * 2^400 and kp is small (< 2^12):
- Weak RSA Key Generation via Base Representation (Sharif CTF 2016)
- When gcd(e, phi(n)) = g > 1, standard RSA decryption fails because d = e^(-1) mod phi(n) doesn't exist. Instead:
- RSA with gcd(e, phi(n)) > 1 (CSAW 2015)
- ed primes (hardware RNG faults producing primes with fixed bit patterns), combine with Coppersmith's method to recover remaining random bits. See advanced-math.md for Coppersmith.
- Batch GCD for Shared Prime Factoring (BSidesSF 2025)
- Two RSA moduli N1=p1·q1, N2=p2·q2 share t low (LSB), high (MSB), or middle bits of p1,p2 (e.g., p1 ≡ p2 (mod 2^t)), but gcd(N1,N2)=1 so batch GCD fails. Lattice (May-Ritzenhofen 20
- Implicit Factoring via Shared LSB/MSB — Implicit Factoring (Implicit factoring)
- Given only the CRT (Chinese Remainder Theorem) exponents (dp, dq, qinv) from a partial PEM (Privacy Enhanced Mail) key leak (e.g., bottom portion of private key file), recover the
- RSA Partial Key Recovery from dp dq qinv (0CTF 2016)
- RSA signing service with intermittent single-bit errors in private exponent d during CRT computation. Collect valid and faulty signatures, then detect which bit flipped.
- RSA-CRT Fault Attack / Bit-Flip Recovery (CSAW CTF 2016)
- Service decrypts any ciphertext except the target flag ciphertext. Exploit RSA's multiplicative homomorphism: Dec(a * b mod n) = Dec(a) * Dec(b) mod n.
- RSA Homomorphic Decryption Oracle Bypass (ECTF 2016)
- RSA modulus composed of many small prime factors (primes < 251, each appearing ~1500 times). Factor n, then use CRT to decompose decryption.
- RSA with Small Prime Factors and CRT Decomposition (Hack The Vote 2016)
- Recover RSA private key bits via Kocher's timing attack when the number of modular subtractions during Montgomery reduction is leaked.
- RSA Timing Attack on Montgomery Reduction (DEF CON 2017)
- Forge PKCS#1 v1.5 RSA signatures when e=3 by constructing a value whose cube root produces valid padding without knowing the private key.
- Bleichenbacher Low-Exponent RSA Signature Forgery (Google CTF 2017)
- RSA where q = k*p + delta for a known small constant k and unknown small delta. Since p ≈ sqrt(N/k), approximate q_approx = k * isqrt(N // k) + 2^512 as an upper bound. The univari
- Coppersmith Small Roots for Linearly Related Primes (Tokyo Westerns 2017)
- Infineon RSA library generates keys with structured primes (detectable via fingerprint). Factor 512-bit keys in minutes:
- ROCA Attack on RSA CVE-2017-15361 (EasyCTF IV)
- Key generation picks prime p, then sets q = e^(-1) mod p and rerolls until q is prime. The dependency e*q ≡ 1 (mod p) means e*q = k*p + 1 for some integer k with 0 < k < e (since q
- Dependent-Prime RSA: q = e^-1 mod p (TokyoWesterns CTF 4th 2018)
- Three RSA moduli N1 = p1*p2, N2 = p1*p3, N3 = p2*p3 share primes pairwise (every pair has exactly one common factor). A single pairwise gcd reveals the shared prime, giving a compl
- RSA Three-Key Pairwise GCD Triangle (Trend Micro 2018)
- Modulus is generated as n = p*p*q (not the usual p*q). Naive phi = (p-1)*(q-1) is wrong — real totient is phi = p*(p-1)*(q-1). If gcd(e, phi) != 1, reduce ciphertext to smaller fie
- RSA n = p^2 q Schmidt-Samoa Variant (ASIS Finals 2018)
- Oracle encrypts arbitrary plaintexts with a hidden RSA key but does not disclose n. Compute m^e - enc(m) for two plaintexts; both differences are multiples of n, so their GCD equal
- Modulus Recovery via GCD of Encryption Residuals (X-MAS CTF 2018)
- Decrypt oracle refuses to decrypt the target ciphertext directly but accepts multiplications. Because (-1)^e ≡ -1 (mod n), multiplying by pow(-1, e, n) flips the plaintext sign mod
- Textbook RSA Negation via encrypt(-1) (X-MAS CTF 2018)
- Challenge publishes several linear/polynomial combinations of p and q, e.g. c1 = p^p mod q, c2 = (p+q)^(p+q) mod n. Form two expressions both divisible by the target prime, then ta
- Poly-Exponent RSA: GCD of p^p Combinations (ASIS Finals 2018)
- LSB oracle leaks the least significant bit of m * 2^i mod n, but the binary search converges inconsistently (oracle gives slightly wrong answers at random). Run the full recovery l
- Biased LSB Oracle with Mode-of-Runs Recovery (CSAW CTF 2018)
- Clean LSB oracle O(c) returns LSB of Dec(c) (parity: m mod 2). With textbook RSA, query c·2^e mod n → oracle tells whether 2m mod n is even, i.e., 2m < n iff parity 0. Binary searc
- LSB Oracle Binary Search (Clean Parity Oracle) — LSB oracle binary-search
- Low-exponent RSA (e = 3) with padded plaintext where m^3 > n, so naive cube root fails. AES-CTR ciphertext reveals the plaintext length (CTR preserves length), so you know exactly
- Cube-Root Wraparound via AES-CTR Length Hint (hxp 2018)
- Key generator constructs p = next_prime(2^k + random_small_delta) where delta is bounded by a few bits. Two independent keys generated with the same k converge on the same next pri
- RSA p = next prime(2^k + small) Shared-Prime Batch GCD (ASIS Finals 2018)
- Custom "polynomial bit sum" cipher encrypts PNG bytes as C = sum(bit_i * (exp^i + (-1)^i)). The key length (≤512 bits) means at most 64 bytes of plaintext are affected. Since PNG's
- PNG Encryption Bounded by 512-bit Key → Trailer Replacement (ASIS Finals 2018)
- Oracle decrypts ciphertext and returns the plaintext but hides the modulus N. Send two related ciphertexts c and c * 2^e. The decrypted plaintexts are m and (2m) mod N. If 2*m != (
- Modulus Recovery via Plaintext Malleability (X-MAS 2018)
- Server reads d_p into a buffer via fgets() that lacks a bounds check. Sending 33+ null bytes NULL-terminates d_p_str so the parsed integer is 0. The CRT path computes m_2 = 0^0 = 1
- RSA CRT d p NULL-Byte Overflow Primes Leak (P.W.N. CTF 2018)
- Unpadded RSA refuses to sign certain messages (blacklist), but multiplicative homomorphism lets you decompose the forbidden message m into coprime factors m = x * y mod N, request
- Textbook RSA Signature Blinding via Message Factoring (P.W.N. CTF 2018)
- Server truncates username[strlen(username)-1] = 0 to strip the trailing newline. Passing an empty username writes the null byte to the byte *before* the buffer — which turns out to
- Last-Byte Modulus Overwrite via strlen-1 Null Truncation (OTW Advent 2018)
- (rsaos): Shell exposes RSA(foldhash(cmd)) as a "signature" where foldhash is a 10-byte digest built from a CRC-like, factorable fold. Privileged commands are blocked, but signature
- CRC32 Collision Oracle + RSA Homomorphic Signature Forgery (BSidesSF 2019)

## Tools

python, pycryptodome, sympy, gmpy2, sage, fpylll, file, numpy, git, john, radare2, strings

## Phases

### analysis: Recognize CRC32 Collision Oracle + RSA Homomorphic Signature Forgery (BSidesSF 2019)

(rsaos): Shell exposes RSA(foldhash(cmd)) as a "signature" where foldhash is a 10-byte digest built from a CRC-like, factorable fold. Privileged commands are blocked, but signatures for arbitrary strings are handed out. Pick a target privileged command whose fold value factors entirely into primes < 2^32. For each small factor f_i, use crchack to craft an innocuous command whose CRC32 equals f_i exactly, get its signature, and multiply them modulo N. RSA's multiplicativity means the product is the signature of the fold *product*, which is the target fold.

### exploitation: CRC32 Collision Oracle + RSA Homomorphic Signature Forgery (BSidesSF 2019)

Apply the documented crc32 collision oracle + rsa homomorphic signature forgery (bsidessf 2019) technique with challenge-specific parameters and inspect the result.

```python
from primefac import primefac
import subprocess, random

def find_cmd_crc(target_crc):
    while True:
        open('/tmp/cmd', 'w').write(f'echo {random.randint(0, 10000)}')
        cmd = subprocess.check_output(['./crchack/crchack', '/tmp/cmd', hex(target_crc)])
        if b'\n' not in cmd:
            return cmd

def find_cmd_fac(priv):
    while True:
        c = f'{priv} {random.randint(0, 10000)}'.encode()
        fs = list(primefac(foldhash(c)))
        if all(f < 2**32 for f in fs):
            return c, fs

priv_cmd, factors = find_cmd_fac('get-flag')
t = 1
for f in factors:                               # each factor fits in CRC32 range
    cmd = find_cmd_crc(f)
    _, sig = get_sig(cmd)                        # oracle signs arbitrary cmd
    t = (t * sig) % N                            # RSA: s1*s2 = sign(h1*h2)
send_priv(priv_cmd, sig=hex(t % N))              # forged signature for get-flag
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/rsa-attacks-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-pq-validation-bypass-bearcatctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-cube-root-crt-when-gcde-phi-1-bearcatctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#factoring-n-from-multiple-of-phin-bearcatctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-signature-forgery-via-multiplicative-homomorphism-mma-ctf-2015
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#weak-rsa-key-generation-via-base-representation-sharif-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-with-gcde-phin-1-csaw-2015
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#batch-gcd-for-shared-prime-factoring-bsidessf-2025
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#implicit-factoring-via-shared-lsbmsb-implicit-factoring-implicit-factoring
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-partial-key-recovery-from-dp-dq-qinv-0ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-crt-fault-attack-bit-flip-recovery-csaw-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-homomorphic-decryption-oracle-bypass-ectf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-with-small-prime-factors-and-crt-decomposition-hack-the-vote-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-timing-attack-on-montgomery-reduction-def-con-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#bleichenbacher-low-exponent-rsa-signature-forgery-google-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#coppersmith-small-roots-for-linearly-related-primes-tokyo-westerns-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#roca-attack-on-rsa-cve-2017-15361-easyctf-iv
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#dependent-prime-rsa-q-e-1-mod-p-tokyowesterns-ctf-4th-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-three-key-pairwise-gcd-triangle-trend-micro-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-n-p2-q-schmidt-samoa-variant-asis-finals-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#modulus-recovery-via-gcd-of-encryption-residuals-x-mas-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#textbook-rsa-negation-via-encrypt-1-x-mas-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#poly-exponent-rsa-gcd-of-pp-combinations-asis-finals-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#biased-lsb-oracle-with-mode-of-runs-recovery-csaw-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#lsb-oracle-binary-search-clean-parity-oracle-lsb-oracle-binary-search
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#cube-root-wraparound-via-aes-ctr-length-hint-hxp-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-p-next-prime2k-small-shared-prime-batch-gcd-asis-finals-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#png-encryption-bounded-by-512-bit-key-trailer-replacement-asis-finals-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#modulus-recovery-via-plaintext-malleability-x-mas-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#rsa-crt-d-p-null-byte-overflow-primes-leak-pwn-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#textbook-rsa-signature-blinding-via-message-factoring-pwn-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#last-byte-modulus-overwrite-via-strlen-1-null-truncation-otw-advent-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/rsa-attacks-2.md#crc32-collision-oracle-rsa-homomorphic-signature-forgery-bsidessf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
