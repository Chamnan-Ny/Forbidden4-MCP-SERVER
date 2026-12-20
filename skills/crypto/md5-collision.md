---
id: gap-crypto-md5-collision
name: MD5 collision and dispatcher bypass
description: Detect MD5-based dispatch bugs, case/type mismatches, and real collision opportunities.
category: crypto
triggers: [md5, collision, dispatcher, hash comparison, hashcrack]
tools: [python3, hashcat]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 70
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-crypto-ctfs-tricks-2ad8c4]
references: [skill:crypto-category-overview, skill:challenge-crypto-ctfs-tricks-2ad8c4]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [hashclash, fastcoll]
---
# MD5 collision and dispatcher bypass

## Steps

### 1. Find the comparison

```bash
strings -a "{attachment}" | grep -iE 'md5|hash|digest|invalid|valid' | head -40
```

Look for `md5(input).hexdigest()` compared to a stored string, or a command dispatcher that keys on a hash.

### 2. Test representation bugs first

Many "MD5 collision" challenges are actually type/case mismatches:

```python
import hashlib
data = b"show"
h = hashlib.md5(data).hexdigest()
print(h, h.upper())
print(h == h.upper())          # False: case mismatch
print(hashlib.md5(b"show").digest() == h.encode())  # bytes vs hex
```

Try uppercase entries, bytes-vs-hex comparisons, and inputs that hash to the same prefix.

### 3. Use a real collision when required

```bash
command -v fastcoll >/dev/null && fastcoll -p "{attachment}" -o c1.bin c2.bin
command -v hashclash >/dev/null && hashclash -m md5 -p "{attachment}" || true
```

If neither is installed, use a known 128-byte MD5 collision pair and adapt the dispatcher's expected length. Verify both files hash identically before submitting.

## Expected

The dispatcher accepts the crafted input, or the collision pair passes the equality check.
