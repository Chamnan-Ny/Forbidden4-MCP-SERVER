---
id: crypto-side-channel-power-analysis
name: Side-channel power analysis (CPA/DPA) on traces
description: "Analyze power or EM trace captures with alignment, Hamming-weight/distance leakage models, Pearson CPA, and difference-of-means DPA to recover subkeys and verify full keys."
category: crypto
triggers: ["power analysis", "side-channel", "side channel", "cpa", "dpa", "power trace", "hamming weight", "hamming distance", "leakage model", "chipwhisperer", "oscilloscope", "traces.npy"]
tools: ["python3"]
optional_tools: ["python3", "numpy", "scipy", "chipwhisperer", "sage"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 90
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, gap-crypto-bleichenbacher]
references: [skill:crypto-category-overview, skill:gap-crypto-bleichenbacher]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://chipwhisperer.readthedocs.io/"
source_license: "Reference-documentation"
---
# Side-channel power analysis (CPA/DPA) on traces

Use for trace files, oscilloscope captures, or a solver containing power-trace analysis code.

## Workflow

1. **Inventory traces and metadata.** Identify trace array shape (traces x samples), plaintext/ciphertext inputs, sample rate, trigger/sync, and target operation. Locate the leakage window around a known operation (for AES: first-round S-box output or last-round Hamming distance).
2. **Align and condition.** Inspect mean traces to find the active window. Align traces using a distinctive peak or cross-correlation, remove DC offset, and optionally band-pass filter. Too-large windows waste time: start with the S-box region.
3. **CPA.** For each key byte guess k in 0..255, compute a predicted intermediate (for AES `Sbox[p ^ k]`), map it to a Hamming-weight or Hamming-distance leakage model, and compute Pearson correlation against every sample. The correct byte produces a consistent correlation peak; validate with a second independent trace subset.
4. **DPA.** Partition traces by a predicted bit of the intermediate, average each group, and difference means. Scan sample offsets; repeat for each subkey bit or byte. This is useful when the leakage model is unknown.
5. **Escalate and verify.** Try multiple models and windows, handle masking/desynchronization, and use template attacks or second-order analysis if first-order CPA fails. Reconstruct the full key, verify with an encryption/decryption test vector, and record trace count, window, model, and peak correlation per byte.

## Guardrails

Only use authorized/local trace datasets. Do not run expensive full-grid searches without bounding memory and runtime.

## Research basis

- Primary reference: https://chipwhisperer.readthedocs.io/ and https://chipwhisperer.readthedocs.io/en/latest/analyzer-api.html
- Secondary reference: https://learn.chipwhisperer.io/courses/sca101
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:128] if path.is_file() else b""
print("artifact:", path.name, "suffix:", path.suffix, "size:", path.stat().st_size if path.is_file() else 0, "head_hex:", data[:16].hex())
try:
    import importlib.util
    if path.suffix == ".npy" and importlib.util.find_spec("numpy"):
        import numpy as np
        arr = np.load(path, mmap_mode="r")
        print("npy_shape:", arr.shape, "dtype:", arr.dtype)
    elif path.suffix in {".csv", ".txt"} and path.is_file():
        lines = path.read_text(errors="replace").splitlines()[:3]
        print("text_preview_widths:", [len(line.split(",")) for line in lines])
except Exception as exc:
    print("shape_probe_error:", type(exc).__name__, str(exc)[:120])
print("helpers:", {name: bool(__import__("importlib").util.find_spec(name)) for name in ["numpy", "scipy", "chipwhisperer"]})
```
