---
id: gap-crypto-hash-length-extension
name: Hash length extension
description: Extend a secret-prefix MAC and generate a valid forged message/hash pair.
category: crypto
triggers: [hash length extension, mac, sha1, md5, secret prefix]
tools: [python3]
artifacts: [.txt, .json]
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-john-the-ripper-cc5028]
references: [skill:crypto-category-overview, skill:challenge-john-the-ripper-cc5028]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Hash length extension

## Steps

### 1. Inspect the MAC and message

```python
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:1000])
# Install hashpump/hash_extender or adapt a length-extension implementation
# for the exact hash (MD5/SHA1/SHA256) and digest length.
```

### 2. Generate the forged pair

```bash
# Example with hash_extender:
# hash_extender --data 'user=guest' --secret 16 --append '&admin=1' \
#   --format sha1 --signature <known_mac>
echo "Use hash_extender/hashpump with the known MAC, message, and secret length."
```

## Expected

A forged message and valid MAC for `admin=1` or the flag parameter.
