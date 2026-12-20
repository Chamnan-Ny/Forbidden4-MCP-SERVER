---
id: gap-web-source-review
name: HTML and JavaScript source review
description: Scan HTML/JS/comments, decode embedded base64/hex, and recover split or hidden flags.
category: web
triggers: [view source, html, javascript, comment, base64, source code]
tools: [strings, grep, python3]
artifacts: [.html, .htm, .js, .txt]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-elyasuuuuu-s-portfolio-official-write-up-cc45af]
references: [skill:web-category-overview, skill:challenge-elyasuuuuu-s-portfolio-official-write-up-cc45af]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# HTML / JavaScript source review

## Steps

### 1. Extract comments, scripts, and encoded blobs

```bash
grep -aoE '<!--.*?-->' "{attachment}" 2>/dev/null | head -40
grep -aoE 'base64|atob\(|fromCharCode|eval\(|flag\{' "{attachment}" 2>/dev/null | head -60
strings -a "{attachment}" | grep -aE 'flag|ctf|secret|token' | head -60
```

### 2. Decode base64/hex fragments

```python
import base64
import re
from pathlib import Path

text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:2000])
for token in re.findall(r"[A-Za-z0-9+/=]{16,}", text):
    for label, raw in (("b64", token), ("b64rev", token[::-1])):
        try:
            decoded = base64.b64decode(raw + "=" * (-len(raw) % 4))
            print(label, decoded[:300])
        except Exception:
            pass
for token in re.findall(r"\b[0-9a-fA-F]{16,}\b", text):
    try:
        print("hex", bytes.fromhex(token)[:300])
    except Exception:
        pass

# Recombine split flags: a comment prefix + a decoded suffix.
fragments = re.findall(r"[A-Za-z0-9_]{2,32}\{[^}\n]*", text)
decoded_values = []
for token in re.findall(r"[A-Za-z0-9+/=]{16,}", text):
    try:
        decoded_values.append(base64.b64decode(token + "=" * (-len(token) % 4)).decode("latin-1", "ignore"))
    except Exception:
        pass
for prefix in fragments:
    if "}" in prefix:
        continue
    prefix = prefix.replace("-->", "").strip()
    for suffix in decoded_values:
        candidate = prefix + suffix
        if "}" in candidate:
            print("combined", candidate[:300])
```

## Expected

A flag split across HTML comments, JavaScript strings, or a base64/hex blob.
