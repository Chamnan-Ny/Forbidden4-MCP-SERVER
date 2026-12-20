# Severed Symmetry

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-214E9E97D8A87439`
> Repository: hax1ng/css-ctf-2026-return-of-nexus
> Original path: crypto/severed-symmetry/README.md
> Source: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/crypto/severed-symmetry/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

As the Kuiper Belt Relay reboots, your terminal intercepts an encrypted archive belonging to the Ætheric Order. Its contents survived The Severance, but the private key did not; only the encryption program, public equations, and ciphertext remain. The Order is already moving to reclaim it; recover the access key hidden inside before their secrets disappear into the Nexus again. Attachments: source.py — the encryption program (included). out.txt — the public key (34 expanded polynomials) and the ciphertext (3 blocks), as JSON. Omitted here for size (see Files). No private key is given. This is a multivariate public-key scheme, and the whole challenge is a structural key-recovery.

## Concept

Reproduce the documented solution for Severed Symmetry and recover the flag.

## Objective

Reproduce the documented solution for Severed Symmetry and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)
- Flag

## Tools

python, file, sage

## Phases

### exploitation: Exploitation

The attack is a four-stage pipeline. The structural/linear-algebra stages use SageMath; the 17⁴-per-block vinegar search is a tiny C++ brute force. Heavy stages were run on the kracken compute host. Stage 1 — structural recovery (solve.py, run with sage-run). It parses out.txt, builds the quartic-coefficient matrix, takes its 16-dim left kernel to recover the w-layer, computes the common Hessian radical, fixes the fiber-lift maps, interpolates each ciphertext fiber's 18 OV coordinates down to qu

```python
Wbasis = Q.left_kernel().basis_matrix()              # 16 combinations killing quartics
assert Wbasis.nrows() == 16
Wcoeff = np.mod(np.rint(wb @ coeff).astype(np.int64), P)
assert np.all(Wcoeff[:, degree >= 3] == 0)           # cubic terms vanish too → pure w-layer
...
assert all(np.all((O.T @ H[a] @ O) % P == 0) for a in range(18))   # oil is totally isotropic
```

### exploitation: Exploitation (command 2)

The attack is a four-stage pipeline. The structural/linear-algebra stages use SageMath; the 17⁴-per-block vinegar search is a tiny C++ brute force. Heavy stages were run on the kracken compute host. Stage 1 — structural recovery (solve.py, run with sage-run). It parses out.txt, builds the quartic-coefficient matrix, takes its 16-dim left kernel to recover the w-layer, computes the common Hessian radical, fixes the fiber-lift maps, interpolates each ciphertext fiber's 18 OV coordinates down to qu

```bash
scp solve.py out.txt kracken:/tmp/ && ssh kracken 'cd /tmp && sage-run solve.py'
... recovered 16 quadratic outer coordinates
... oil dimension 12 found by Hessian kernels
... wrote prepared.json
```

### exploitation: Exploitation (command 3)

The attack is a four-stage pipeline. The structural/linear-algebra stages use SageMath; the 17⁴-per-block vinegar search is a tiny C++ brute force. Heavy stages were run on the kracken compute host. Stage 1 — structural recovery (solve.py, run with sage-run). It parses out.txt, builds the quartic-coefficient matrix, takes its 16-dim left kernel to recover the w-layer, computes the common Hessian radical, fixes the fiber-lift maps, interpolates each ciphertext fiber's 18 OV coordinates down to qu

```bash
g++ -O2 -o solve_oil solve_oil.cpp && ./solve_oil
block 0 rank 12 vinegar 4 16 6 11 oil 7 14 8 16 9 9 5 16 12 11 2 1
block 1 rank 12 vinegar 4 14 12 0 oil 10 0 4 14 2 7 14 10 15 12 10 9
block 2 rank 12 vinegar 16 7 1 3 oil 15 3 14 13 7 6 0 0 5 6 5 4
block 0 solutions 1          # exactly one preimage per block
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- A multivariate scheme that composes a triangular quadratic layer with an unbalanced Oil-and-Vinegar layer leaks its structure through degree and Hessian rank — you never need to recover the secret affine maps directly.
- Degree separation (the w-layer stays degree 2 while the OV layer hits degree 4) hands you the outer coordinates as the left kernel of the quartic-coefficient matrix.
- The OV weakness is the totally isotropic oil subspace: once found, guessing the few vinegar variables linearises the system, so each ciphertext fiber has a single cheap preimage (17⁴ guesses × a 12-variable linear solve).
- Always re-encrypt recovered preimages with the original program — an exact ciphertext match turns a plausible attack into a proof.

## Source

- Repository: `hax1ng/css-ctf-2026-return-of-nexus`
- Path: `crypto/severed-symmetry/README.md`
- Commit: `7cbcbb44022c3743af5d20968d431f7a55caf583`
- URL: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/crypto/severed-symmetry/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
