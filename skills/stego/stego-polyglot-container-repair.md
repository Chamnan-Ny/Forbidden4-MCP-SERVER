---
id: stego-polyglot-container-repair
name: Polyglot files, appended data, and container repair
description: "Analyze and repair polyglot/truncated/corrupted files across PNG/ZIP/PDF/JPEG/GIF/MP4/email formats and recover embedded payloads."
category: stego
triggers: ["polyglot", "appended data", "embedded archive", "truncated", "corrupt png", "chunk", "crc", "carving", "zip overlay", "pdf polyglot", "gif", "mp4 atom"]
tools: ["python3"]
optional_tools: ["binwalk", "foremost", "zip", "unzip", "pngcheck", "exiftool", "mutool", "python3", "7z"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [stego-category-overview, polyglot-files-and-multi-format-parsing]
references: [skill:stego-category-overview, skill:polyglot-files-and-multi-format-parsing]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Polyglot files, appended data, and container repair

Use when an artifact contains multiple formats or fails normal parsers because
headers/chunks/lengths are malformed or concatenated.

## Workflow

1. **Map signatures/offsets**: scan for magic bytes of common formats, parse
   container structures (PNG chunks, ZIP central directory, PDF objects/xref,
   JPEG markers, GIF blocks, MP4 atoms, email MIME) and identify overlays or
   concatenated streams.
2. **Repair systematically**: fix chunk lengths/CRC, missing end markers,
   corrupted central-directory offsets, or truncated headers on a copy; use
   format-aware tools and custom parsers, not blind overwrite.
3. **Extract layers**: recover each embedded format independently; inspect
   metadata/comments/palette/extra fields; scan extracted data for flags or
   keys; preserve mapping from payload byte offset to source file.
4. **Polyglot validation**: test the repaired/extracted file with its real
   parser; for multi-format files, verify each view and record which bytes
   satisfy each format.
5. **Chain**: if a recovered archive/image is encrypted, pass the artifact and
   key derivation clues to the relevant crypto/stego skill.

## Evidence

Save repaired artifacts with hashes and record every byte offset/CRC change.
Never modify the original evidence file.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["png", "zip", "pdf", "jpeg", "gif", "iend", "pk", "%pdf", "magic", "chunk", "crc", "trailer"]
optional = ["binwalk", "foremost", "zip", "unzip", "pngcheck", "exiftool", "mutool", "python3", "7z"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
