---
id: challenge-secret-code-186-solves-50-points-e1ada7
name: Secret Code, 186 solves, 50 points)
description: From the description we can assume that snub_wrestle is the xor key. What we have to do is to xor the encrypted flag with this key. After some confusion and trial and error it turned out that the colons needed to be removed, so the first byte would be 0x11 rather than 0x01. After this the remaining part is straight forward. Converting snub_wrestle to hex = 73 6E 75 62 5F 77 72 65 73 74 6C 65 We need to xor each character of the original flag string with each character of the secret key snub_wrestle so we need a for loop.
category: crypto
triggers: [secret code 186 solves 50 points, xor, 2023 buckeye ctf, secret, code, solves, points]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-3a7a8d61a1ca
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Secret Code, 186 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-3a7a8d61a1ca.json` (`TECH-DCF29573B85D11C2`)
**Source validation:** `imported`

## When to use

- Secret Code, 186 solves, 50 points)
- xor
- 2023 Buckeye CTF

## Steps

### 1. Solution

From the description we can assume that snub_wrestle is the xor key. What we have to do is to xor the encrypted flag with this key. After some confusion and trial and error it turned out that the colons needed to be removed, so the first byte would be 0x11 rather than 0x01. After this the remaining part is straight forward. Converting snub_wrestle to hex = 73 6E 75 62 5F 77 72 65 73 74 6C 65 We need to xor each character of the original flag string with each character of the secret key snub_wres Documented artifact: encrypted_message_hex = "110d01042413420b540033091c5e1e3d2a272d161d010e3a043c10110b1b1b0b1409" xor_key = "snub_wrestle" encrypted_message = [int(encrypted_message_hex[i:i+2], 16) for i in range(0, len(encrypted_message_hex), 2)] key = [ord(char) for char in xor_key] decrypted_message = [] for i in range(len(encrypted_message)): decrypted_char = encrypted_message[i] ^ key[i % len(key)] decrypted_message.append(decrypted_char) decrypted_message = ''.join([chr(char) for char i

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
