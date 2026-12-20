---
id: challenge-break-it-b82b2b
name: Break It
description: 1. It's a base32 encoded string. We can use base32 to decode that: 2. It seems to me that this is a base64 encoded string. We can use base64 to decode this: Double encoded? Another base32. We can pipe (|) the base64 decoded output to base32: 3. It's a base32 encoded string. We got a base58 string. This time we got a hexadecimal string. We can use xxd to convert to string: base64 again. Got it! 4. For the sake of simplicity, I'll use CyberChef to decode that: Output: that_is_a_lot_of_bases 5. Again, copy and paste it to CyberChef: Ahh... CyberChef Magic recipe won't do it. Let's do it manually:
category: misc
triggers: [break it, encoding, tryhackme, break]
tools: [file, cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-c898368fbbda
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [dcode]
---
# Break It

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c898368fbbda.json` (`TECH-EAD2EC47B01CADA4`)
**Source validation:** `imported`

## When to use

- Break It
- encoding
- TryHackMe

## Steps

### 1. Background

Can you break the code? Difficulty: Medium Overall difficulty for me: Medium

**Expected:** This challenge requires the basic knowledge of base decoding/encoding.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
