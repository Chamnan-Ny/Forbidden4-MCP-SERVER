---
id: gap-crypto-hash-crack
name: Hash cracking with wordlist
description: Identify a hash and crack it against the mounted rockyou wordlist.
category: crypto
triggers: [hash, sha512, sha256, md5, password, crack, wordlist]
tools: [python3, strings]
artifacts: [.txt, .json, .hash]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, cryptohack-chaos]
references: [skill:crypto-category-overview, skill:cryptohack-chaos]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Hash cracking

## Steps

### 1. Identify and crack the hash

```python
import hashlib
import re
from pathlib import Path

text = Path(r"{attachment}").read_text(errors="ignore")
hashes = re.findall(r"\b[0-9a-fA-F]{32,128}\b", text)
print("hashes", [len(item) for item in hashes[:5]])
wordlist = Path("/wordlists/rockyou.txt")
if not wordlist.is_file():
    wordlist = Path("/usr/share/wordlists/rockyou.txt")
algorithms = {32: "md5", 40: "sha1", 64: "sha256", 128: "sha512"}
for target in hashes[:5]:
    algo = algorithms.get(len(target))
    if not algo or not wordlist.is_file():
        continue
    target = target.lower()
    with wordlist.open("rb") as handle:
        for index, line in enumerate(handle, 1):
            password = line.rstrip(b"\r\n")
            if hashlib.new(algo, password).hexdigest() == target:
                text = password.decode("latin-1", "replace")
                print("CRACKED", algo, text)
                print("FLAG", "{flag_prefix}" + "{" + text + "}")
                raise SystemExit(0)
            if index % 2_000_000 == 0:
                print("tried", index, flush=True)
    print("not found", algo, target[:20])
```

## Expected

The password whose digest matches the target hash; combine it with the challenge prefix.
