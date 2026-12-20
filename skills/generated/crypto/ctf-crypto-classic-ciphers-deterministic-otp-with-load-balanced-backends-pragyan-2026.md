---
id: ctf-crypto-classic-ciphers-deterministic-otp-with-load-balanced-backends-pragyan-2026
name: CTF Crypto - Classic Ciphers - Deterministic OTP with Load-Balanced Backends (Pragyan 2026)
description: (DumCows): Service encrypts data with deterministic keystream that resets per connection. Multiple backends with different keystreams behind a load balancer.
category: crypto
triggers: [deterministic otp with load-balanced backends pragyan 2026, xor, crypto, ctf, classic, ciphers, deterministic, otp, load-balanced, backends]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-classic-ciphers-deterministic-otp-with-load-bala
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Classic Ciphers - Deterministic OTP with Load-Balanced Backends (Pragyan 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-classic-ciphers-deterministic-otp-with-load-balanced-backends-prag-e289680.json` (`TECH-598A973DA9232F57`)
**Source validation:** `tested`

## When to use

- Deterministic OTP with Load-Balanced Backends (Pragyan 2026)
- xor
- crypto

## Steps

### 1. Recognize Deterministic OTP with Load-Balanced Backends (Pragyan 2026)

(DumCows): Service encrypts data with deterministic keystream that resets per connection. Multiple backends with different keystreams behind a load balancer.

### 2. Deterministic OTP with Load-Balanced Backends (Pragyan 2026)

Apply the documented deterministic otp with load-balanced backends (pragyan 2026) technique with challenge-specific parameters and inspect the result.

```python
def recover_keystream(known, ciphertext):
    return bytes(k ^ c for k, c in zip(known, ciphertext))

def decrypt(keystream, target_ct):
    return bytes(k ^ c for k, c in zip(keystream, target_ct))
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
