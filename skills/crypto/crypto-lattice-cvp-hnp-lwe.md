---
id: crypto-lattice-cvp-hnp-lwe
name: Lattice reduction: CVP, HNP, LWE, and truncated LCG
description: "Recognize and solve lattice-based crypto challenges including hidden number problems, biased ECDSA nonces, truncated LCGs, LWE/RLWE, NTRU, knapsack, and HSSP."
category: crypto
triggers: ["lattice", "lll", "bkz", "cvp", "svp", "hidden number", "hnp", "lwe", "rlwe", "ntru", "knapsack", "subset sum", "truncated lcg", "biased nonce"]
tools: ["python3"]
optional_tools: ["sage", "fpylll", "python3", "z3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 93
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, gap-crypto-lll-bkz]
references: [skill:crypto-category-overview, skill:gap-crypto-lll-bkz]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Lattice reduction: CVP, HNP, LWE, and truncated LCG

Use when recovering a secret from approximate/integer linear relations:
ECDSA/DSA nonce bias or partial nonce, truncated LCG, subset-sum/knapsack,
LWE/RLWE, NTRU, HSSP/AHSSP, or hidden-number problems.

## Workflow

1. **Normalize the equations** into modular linear form
   `A*x + e = b (mod q)` with known error bounds. Write down every known
   constant, leak width, sign, and unknown range before building a lattice.
2. **Choose the construction**:
   - HNP / biased nonces: transform `s_i*k_i - h_i = r_i*d (mod q)` into an
     HNP lattice; account for leaked prefix/suffix bits and recover `d mod q`
     via LLL/BKZ; test small bit corrections only after lattice output.
   - Truncated LCG: build a lattice on leaked high bits of consecutive states,
     or recover multiplier/increment first if unknown.
   - LWE/RLWE: flatten ring/module equations to plain LWE if needed; use
     primal/dual embedding or Kannan embedding and check secret/error bounds.
   - Subset sum/knapsack: low-density lattice with embedding; validate weight
     vector bit-for-bit.
   - NTRU/HSSP: build orthogonal or embedding lattice and check candidates
     against original equations.
3. **Tune reduction**: start with LLL; for slightly larger dimension use BKZ
   (`block_size=20..40`, increase with dimension). Verify rank, determinant,
   scaling of rows, and that recovered vectors satisfy the original modulus.
4. **Extract and verify** the secret against fresh equations or a known
   plaintext/flag format. If off by a small delta, enumerate a bounded error
   ball rather than guessing unbounded values.
5. **Automate** in Sage/fpylll when dimensions are large; keep exact integer
   matrices and avoid floating point for final recovery.

## Mini template

```text
Given q, samples (a_i, b_i = a_i*x + e_i mod q), bound |e_i| < B:
1. build matrix with q on diagonal and a_i in last column/row
2. scale error coordinates by B and b_i by 1
3. LLL/BKZ -> short vector containing scaled errors
4. recover x, verify all (a_i*x + e_i - b_i) mod q == 0
```

If the lattice output is not short enough, re-check leak width and bounds;
do not simply increase dimension blindly.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["modulus", "nonce", "bits", "lwe", "a =", "b =", "state", "lcg", "signature", "r =", "s =", "public"]
optional = ["sage", "fpylll", "python3", "z3"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
