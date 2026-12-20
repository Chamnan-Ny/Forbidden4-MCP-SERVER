---
id: stego-text-unicode-ai-watermarks
name: Text stego, Unicode tricks, and AI watermark analysis
description: "Detect and decode hidden data in visible/invisible Unicode, whitespace, acrostics, fonts/CSS, emoji, and AI-generated watermark/metadata channels."
category: stego
triggers: ["zero width", "zero-width", "unicode stego", "homoglyph", "whitespace stego", "acrostic", "emoji stego", "font stego", "ai watermark", "word stego", "text stego"]
tools: ["python3"]
optional_tools: ["python3", "tesseract", "exiftool"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [stego-category-overview, gap-stego-whitespace-text]
references: [skill:stego-category-overview, skill:gap-stego-whitespace-text]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Text stego, Unicode tricks, and AI watermark analysis

Use for text, Markdown, HTML, email, chat exports, or documents where hidden
information is encoded in characters/layout rather than cryptographic strength.

## Workflow

1. **Normalize safely on a copy**: compare raw vs NFC/NFKC/NFKD forms; detect
   zero-width/invisible codepoints, bidi controls, unusual spaces, combining
   marks, homoglyphs, and invalid/rare characters.
2. **Decode candidate channels**:
   - presence/order of zero-width chars or whitespace as binary/base encodings
   - capitalization, punctuation, first/last letters, line lengths, word
     counts, acrostics, tab/space patterns
   - homoglyph mapping or Unicode variation selectors carrying bytes
   - emoji/keycap/regional-indicator sequences, HTML/CSS colors, font glyph
     choices, PDF/Office hidden text or metadata
3. **AI watermark/metadata**: inspect generation metadata (EXIF/xmp/C2PA,
   model token distribution/watermark schemes if challenge exposes detector
   code), and check for embedded provenance or stego-derived token choices;
   do not claim a watermark without a verifiable encoding/detector output.
4. **Verify** the decoded payload matches expected format/flag or passes the
   challenge checker; save the codepoint dump/mapping as evidence.

## Guardrails

Do not render active HTML/JS from untrusted documents; use sandboxed conversion
and record raw codepoint offsets.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["zero", "unicode", "whitespace", "emoji", "acrostic", "watermark", "bold", "font"]
optional = ["python3", "tesseract", "exiftool"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
