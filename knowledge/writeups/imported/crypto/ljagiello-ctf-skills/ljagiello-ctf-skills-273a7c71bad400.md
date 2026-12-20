# CTF Crypto - ZKP, Solvers & Advanced Techniques - Shamir Secret Sharing with Reused Polynomial Coefficients (PoliCTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-29CF927B55993624`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/zkp-and-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#z3-smt-solver-guide
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(toxicwaste): KZG commitment scheme publishes shuffled points {alpha^i * G1} for i=0..n. The shuffle hides which point corresponds to which exponent. Recover the exponent ordering using bilinear pairings as an oracle, then extract the toxic waste alpha.

## Concept

(toxicwaste): KZG commitment scheme publishes shuffled points {alpha^i * G1} for i=0..n. The shuffle hides which point corresponds to which exponent. Recover the exponent ordering using bilinear pairings as an oracle, then extract the toxic waste alpha.

## Objective

Apply the documented Garbled Circuits: AES Key Recovery via Metadata Leakage (srdnlenCTF 2026) technique when a challenge shows the same pattern.

## Prerequisites

- Pattern (Housing Crisis): Groth16 verifier has vk_delta_2 == vk_gamma_2, which breaks soundness entirely. Proofs are trivially forgeable. Forgery: Detection: Compare vk_delta_2 and vk_gamma_2 in the verifier contract. If equal, the entire Groth16 scheme collapses — any statement can be "proven." When to check: Always inspect Groth16 verification key constants before attempting complex attacks. A b

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Z3 solves constraint satisfaction - useful when crypto reduces to finding values satisfying conditions.
- Z3 SMT Solver Guide
- (sisyphus): Yao's garbled circuit with free XOR optimization. Circuit designed so normal evaluation only reaches one wire label, but the other is needed.
- Garbled Circuits: Free XOR Delta Recovery (LACTF 2026)
- (spreading-secrets): Coefficients a_1...a_9 are deterministic functions of secret s (via RNG seeded with s). One share (x_0, y_0) is revealed.
- Shamir Secret Sharing with Deterministic Coefficients (LACTF 2026)
- (misdirection): Endpoint has TOCTOU vulnerability: if counter < 4 check happens before increment, allowing concurrent requests to all pass the check.
- Race Condition in Crypto-Protected Endpoints (LACTF 2026)
- (FHAES): Service evaluates AES via garbled circuits with a fixed per-connection key. Exploit garbling metadata rather than AES cryptanalysis.
- Garbled Circuits: AES Key Recovery via Metadata Leakage (srdnlenCTF 2026)
- (Faulty Mayo): One-byte fault injection window in mayo_sign_signature before final s = v + O*x construction. Controlled bit flips across 64 signature queries recover the secret mat
- Post-Quantum Signature Fault Injection: MAYO (srdnlenCTF 2026)
- (Threshold): Preprocessing queue capacity allows collecting many signatures. Fixed challenge construction enables solving 1D noisy linear equations per coefficient.
- Lattice-Based Threshold Signature Attack: FROST (srdnlenCTF 2026)
- (Housing Crisis): Groth16 verifier has vk_delta_2 == vk_gamma_2, which breaks soundness entirely. Proofs are trivially forgeable.
- Groth16 Broken Trusted Setup — delta == gamma (DiceCTF 2026)
- (Dot): DV-SNARG (Designated Verifier Succinct Non-interactive ARGument) for an adder circuit. Must produce 20 valid proofs for wrong answers.
- DV-SNARG Forgery via Verifier Oracle (DiceCTF 2026)
- (toxicwaste): KZG commitment scheme publishes shuffled points {alpha^i * G1} for i=0..n. The shuffle hides which point corresponds to which exponent. Recover the exponent ordering
- KZG Pairing Oracle for Permutation Recovery (UNbreakable 2026)
- When a Shamir SSS implementation reuses the same random polynomial coefficients for every character of the secret, share subtraction cancels the higher-order terms.
- Shamir Secret Sharing with Reused Polynomial Coefficients (PoliCTF 2017)

## Tools

python, pycryptodome, z3, sage

## Phases

### analysis: Recognize Shamir Secret Sharing with Reused Polynomial Coefficients (PoliCTF 2017)

When a Shamir SSS implementation reuses the same random polynomial coefficients for every character of the secret, share subtraction cancels the higher-order terms.

### exploitation: Shamir Secret Sharing with Reused Polynomial Coefficients (PoliCTF 2017)

Apply the documented shamir secret sharing with reused polynomial coefficients (polictf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Standard Shamir: y_i = f_i + a1*x + a2*x^2 + ... (different a_j per character)
# Broken: y_i = f_i + a1*x + a2*x^2 + ... (SAME a_j for all characters)
# Since higher-order terms are identical:
# y_1[i] - y_1[0] = f[i] - f[0]  (for share x=1)
# If f[0] is known (e.g., 'f' from flag prefix):
flag = ''.join(chr(shares[i] - shares[0] + ord('f')) for i in range(len(shares)))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/zkp-and-advanced.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#z3-smt-solver-guide
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#garbled-circuits-free-xor-delta-recovery-lactf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#shamir-secret-sharing-with-deterministic-coefficients-lactf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#race-condition-in-crypto-protected-endpoints-lactf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#garbled-circuits-aes-key-recovery-via-metadata-leakage-srdnlenctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#post-quantum-signature-fault-injection-mayo-srdnlenctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#lattice-based-threshold-signature-attack-frost-srdnlenctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#groth16-broken-trusted-setup-delta-gamma-dicectf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#dv-snarg-forgery-via-verifier-oracle-dicectf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#kzg-pairing-oracle-for-permutation-recovery-unbreakable-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/zkp-and-advanced.md#shamir-secret-sharing-with-reused-polynomial-coefficients-polictf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
