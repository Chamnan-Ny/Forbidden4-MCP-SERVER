---
id: crypto-whitebox-dca-dfa
name: White-box crypto: DCA, DFA, and table extraction
description: "Recognize white-box AES/DES implementations, extract keys with differential computation analysis, differential fault analysis, or lookup-table/encoding analysis, and verify recovered keys."
category: crypto
triggers: ["white-box", "white box", "dca", "differential computation", "dfa", "differential fault", "lookup table", "encoded aes", "whibox", "whitebox aes", "t-box"]
tools: ["python3"]
optional_tools: ["python3", "gdb", "triton", "qemu", "unicorn", "sage"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 90
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, ctf-crypto-modern-cipher-attacks-aes-gcm-with-derived-keys-ehax-2026]
references: [skill:crypto-category-overview, skill:ctf-crypto-modern-cipher-attacks-aes-gcm-with-derived-keys-ehax-2026]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://eprint.iacr.org/2015/753"
source_license: "Reference-documentation"
---
# White-box crypto: DCA, DFA, and table extraction

Use for binaries or source implementing encrypted/obfuscated AES or DES with large lookup tables and encoded states.

## Workflow

1. **Classify the implementation.** Look for table-heavy code, `T-box` style lookups, encoded values, external encodings at input/output, and whether the implementation is AES, DES, or another cipher. Record input/output encoding behavior and whether the key is embedded in tables.
2. **DCA (software DPA).** Collect execution/memory traces (instrumented run, emulator, DBI, or manually logged table indices) for many plaintexts. For each key-byte guess, predict an intermediate (e.g., first-round S-box output), correlate its Hamming weight/distance or table index with the trace, and rank guesses. Use enough traces and verify stability on a held-out subset.
3. **DFA (fault attack).** Run the implementation on the same input, inject a single-byte fault late in the cipher (between the last two MixColumns/AES rounds), and collect correct/faulty output pairs. Solve the differential equations for the last-round key bytes, then invert the key schedule to recover the original key. For encoded implementations, locate the fault point by comparing memory/table indices.
4. **Table and algebraic extraction.** If DCA/DFA is blocked by encodings or redundancy, locate table boundaries (`Sbox`, inverse tables, XOR tables), identify input/output encodings by differential/affine tests, and solve with linear decoding or Gray-box techniques. For DES, target S-box outputs and expansion/permutation layers.
5. **Verify.** Encrypt/decrypt a known test vector with the recovered key and save the trace count, model, fault location, recovered round key, and verification vector.

## Guardrails

Stay within authorized binaries. Avoid massive trace files; sample and stream when possible.

## Research basis

- Primary reference: https://eprint.iacr.org/2015/753 (Differential Computation Analysis)
- Secondary reference: https://blackhat.com/docs/eu-15/materials/eu-15-Sanfelix-Unboxing-The-White-Box-Practical-Attacks-Against-Obfuscated-Ciphers-wp.pdf
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
import math
from collections import Counter
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:1_000_000] if path.is_file() else b""
counts = Counter(data)
entropy = -sum((n / max(1, len(data))) * math.log2(n / max(1, len(data))) for n in counts.values()) if data else 0.0
lower = data.lower()
markers = [m for m in [b"aes", b"whitebox", b"white-box", b"sbox", b"tbox", b"des", b"key"] if m in lower]
print("artifact:", path.name, "bytes_sampled:", len(data), "entropy:", round(entropy, 3), "markers:", [m.decode() for m in markers])
print("checks: table boundaries, encoded state, input/output encoding, external encoding")
```
