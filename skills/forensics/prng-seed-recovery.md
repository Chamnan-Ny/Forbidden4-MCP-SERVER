---
id: gap-forensics-prng-seed-recovery
name: Timestamp-seeded PRNG recovery
description: Recover random.seed(int(time.time()*1000)) from an observed nonce/salt label, then derive the matching key material.
category: forensics
triggers: [prng, random seed, nonce, salt, timestamp, dns label]
tools: [python3, tshark]
artifacts: [.pcap, .pcapng]
requires: [attachment]
auto: true
trusted: true
priority: 88
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-kape-62ce1b]
references: [skill:forensics-category-overview, skill:challenge-kape-62ce1b]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Timestamp-seeded PRNG recovery

Use this when malware calls `random.seed(int(time.time()*1000))` and sends an
encoded nonce/salt (often the `h-` DNS label) before the encrypted payload.

## Steps

### 1. Get the request timestamp

```bash
tshark -r "{attachment}" -Y 'http.request or dns.flags.response==0' -T fields \
  -e frame.time_epoch -e http.request.uri -e dns.qry.name 2>/dev/null | head -40
```

The seed is `int(epoch * 1000)` computed just before the first network action,
so search a small window around the observed packet time.

### 2. Brute-force the seed against the observed label

```python
import base64, random
target = "5cfhaaysohqbk"  # h- label payload, padding removed, lowercased
center_ms = 1795884432472
for seed in range(center_ms - 5000, center_ms + 5000):
    rng = random.Random(seed)
    salt = rng.randbytes(16)
    nonce = rng.randbytes(8)
    if base64.b32encode(nonce).decode().rstrip("=").lower() == target:
        print(seed, salt.hex(), nonce.hex())
        break
```

Typical draw order is salt (16) then nonce (8); verify against the code before
trusting the match. The MCP tool `recover_prng_seed` does this with configurable
draw specs and encodings.

### 3. Use the recovered values in the KDF

```python
import hashlib
key = hashlib.sha256(grain + salt + hostname.encode()).digest()
stream = b""; i = 0
while len(stream) < len(ciphertext):
    stream += hashlib.sha256(key + nonce + i.to_bytes(4, "big")).digest(); i += 1
plaintext = bytes(a ^ b for a, b in zip(ciphertext, stream))
```

Note the order: the stream often includes the nonce between the key and the
counter. Missing it is the usual reason a "correct" key still fails.

## Expected

One unique seed and the exact salt/nonce bytes used by the malware.

## Failure modes

- No match: widen the window; check local timezone vs epoch; the code may draw
  other values first (`randbytes(16)`, `randint`, `getrandbits`).
- Multiple matches: use the footer CRC or a known plaintext to disambiguate.
