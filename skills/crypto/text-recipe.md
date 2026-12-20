---
id: gap-crypto-text-recipe
name: Text decode chains
description: Try base64/hex/base32/ROT13/reversal and concatenated mixed-radix token chains on a text artifact.
category: crypto
triggers: [text, password, encoding, base64, hex, octal, binary, mixed radix, rot13, reversed]
tools: [python3, strings]
artifacts: [.txt, .json, .dat, .csv]
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, challenge-hashing-crypto-101-641af8]
references: [skill:crypto-category-overview, skill:challenge-hashing-crypto-101-641af8]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Text decode chains

## Steps

### 1. Try common one- and two-stage decodes

```python
import base64
import codecs
import re
from pathlib import Path

text = Path(r"{attachment}").read_text(errors="ignore").strip()
print("input", text[:300])
values = [text]
for _ in range(3):
    next_values = []
    for value in values:
        candidates = []
        for decode in (
            lambda x: base64.b64decode(x + "=" * (-len(x) % 4)),
            lambda x: base64.b32decode(x.upper() + "=" * (-len(x) % 8)),
            lambda x: bytes.fromhex(x),
            lambda x: codecs.decode(x, "rot_13").encode(),
            lambda x: x[::-1].encode(),
        ):
            try:
                candidate = decode(value)
                if isinstance(candidate, bytes):
                    candidate = candidate.decode("latin-1", "ignore")
                if candidate and candidate not in next_values:
                    candidates.append(candidate)
            except Exception:
                pass
        next_values.extend(candidates)
    values = next_values[:200]
    for value in values:
        print("candidate", value[:300])
```

### 2. Decode separator-free mixed-radix byte tokens

If the text is one long string of `0x`/`0o`/`0b` (or bare `x`/`o`/`b`) literals, split using fixed widths per base: hex = 2 digits, octal = 3 digits, binary = 8 digits.

```python
import re
s = open(r"{attachment}").read().strip()
pat = re.compile(r'(?:0)?(?:x[0-9a-fA-F]{2}|o[0-7]{3}|b[01]{8})')
tokens = pat.findall(s)
assert ''.join(tokens) == s, "tokenizer did not consume full text"
out = bytearray()
for tok in tokens:
    marker = 'x' if 'x' in tok else ('o' if 'o' in tok else 'b')
    digits = tok[2:] if tok.startswith('0') else tok[1:]
    v = int(digits, {'x': 16, 'o': 8, 'b': 2}[marker])
    if marker == 'b':                 # test ROR1 when binary tokens look high-bit
        v = ((v >> 1) | ((v & 1) << 7)) & 0xff
    out.append(v)
print(out.decode("utf-8", "replace"))
```

If the output is mostly ASCII but some bytes look doubled or high-bit, try toggling the rotation (`ROL1` instead of `ROR1`) per base.

### 3. Follow embedded second-stage hints

Decoded text may provide a short ciphertext and key, e.g. `CT: <hex>`, `KEY: <word>`. Apply the hinted cipher; a common case is repeating-key XOR:

```python
ct = bytes.fromhex(CT_HEX_PLACEHOLDER)
key = b"KEY_PLACEHOLDER"
pt = bytes(b ^ key[i % len(key)] for i, b in enumerate(ct))
print(pt.decode("utf-8", "replace"))
```

## Expected

A readable decoded message or the flag.
