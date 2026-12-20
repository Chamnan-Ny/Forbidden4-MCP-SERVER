---
id: stego-jpeg-dct-adaptive-steganalysis
name: JPEG/DCT and adaptive steganography analysis
description: "Analyze JPEG structure, DCT coefficients, quantization artifacts, stego tools, and appended/metadata payloads for hidden data."
category: stego
triggers: ["jpeg", "jpg", "dct", "jsteg", "f5", "outguess", "uniward", "j-uniward", "steghide", "steganalysis", "exif", "thumbnail"]
tools: ["python3"]
optional_tools: ["exiftool", "binwalk", "stegseek", "steghide", "jpegtran", "imagemagick", "outguess", "python3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [stego-category-overview, jpeg-f5-and-dct-steganography]
references: [skill:stego-category-overview, skill:jpeg-f5-and-dct-steganography]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# JPEG/DCT and adaptive steganography analysis

Use for JPEG/JPG images that hide payloads in metadata, trailing data, or DCT
coefficients.

## Workflow

1. **Container triage**: parse SOI/APPn/COM/DQT/DHT/SOS/EOI markers; inspect
   EXIF/XMP/ICC/thumbnail/comment fields, appended data after EOI, embedded
   archives, and double compression/quant-table anomalies. Check for hidden
   files via `binwalk`/magic carving on a copy.
2. **Tool tests**: run `steghide`/`stegseek` with appropriate wordlists (empty
   password, challenge hints, metadata-derived candidates), `outguess`, `jsteg`
   or `f5` extractors if available; do not skip simple metadata layers.
3. **Coefficient analysis**: extract quantized DCT coefficients (e.g., via a
   custom JPEG parser or library), look for abnormal histogram parity/pairs,
   LSB replacement signatures, calibration-based detection, and per-block
   anomalies. For adaptive stego, use residual/rich-model analysis only as a
   clue—decode the payload if possible.
4. **Recover and verify** the hidden file/message; check format magic, hash,
   or embedded flag; if the payload is encrypted, record key hints and chain
   to the crypto skill.

## Guardrails

Keep the original image unchanged; write extracted data to the workspace and
record hashes/offsets. A high entropy region alone is not proof of stego.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["jfif", "exif", "dqt", "dht", "jpg", "jpeg", "steghide", "comment", "icc", "thumbnail", "trailing"]
optional = ["exiftool", "binwalk", "stegseek", "steghide", "jpegtran", "imagemagick", "outguess", "python3"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
