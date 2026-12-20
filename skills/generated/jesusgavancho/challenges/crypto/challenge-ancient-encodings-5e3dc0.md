---
id: challenge-ancient-encodings-5e3dc0
name: Ancient Encodings
description: Public ctf 11 write-up for Ancient Encodings.
category: crypto
triggers: [ancient encodings, general, ctf 11, ancient, encodings]
tools: [python, pycryptodome]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-861132453af6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Ancient Encodings

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-861132453af6.json` (`TECH-8B36B79CEBF9B1DF`)
**Source validation:** `imported`

## When to use

- Ancient Encodings
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```python
from Crypto.Util.number import bytes_to_long
from base64 import b64encode
from secret import FLAG

def encode(message):
    return hex(bytes_to_long(b64encode(message)))

def main():
    encoded_flag = encode(FLAG)
    with open("output.txt", "w") as f:
        f.write(encoded_flag)

if __name__ == "__main__":
    main()
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```python
from Crypto.Util.number import long_to_bytes
from base64 import b64encode, b64decode

with open("output.txt", "r") as f:
    data = f.read()

data = b64decode(long_to_bytes(int(data, 16)).decode()).decode()

print(data)
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
