---
id: challenge-grades-eba972
name: Grades
description: The source of the website is fully available, so I downloaded it and here is what it looks like: As promised, the entries are encrypted. We will have to decrypt it somehow, but how?
category: crypto
triggers: [grades, general, unknown]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-neton-writeups-2021-b715e4248ee8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Grades

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-neton-writeups-2021-b715e4248ee8.json` (`TECH-20B1AF4F0A5D84FF`)
**Source validation:** `imported`

## When to use

- Grades
- general
- Unknown

## Steps

### 1. Decryption

The encryption function is fully available in the source: The function is available to us in the Dev Tools console! The flag is the first entry of the table, as its the only hardcoded encrypted entry. All the others are computed on load. And here is the proof of concept. NETON{ encrypted with the function is equal to the first 6 letters of ciphertext. Now to just bruteforce the whole flag: var alphabet = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!_{}"; var ciphertext = "nUK<

```bash
function encrypt(_0x40a681) {
    var _0x16b830 = 0x20, _0x561689 = 0x5e, _0x3db275 = 0x0, _0x38a41d = '';
    for (var _0x278871 = 0x0; _0x278871 < _0x40a681['length']; _0x278871++) {
        _0x38a41d = _0x38a41d + String['fromCharCode']((_0x40a681['charCodeAt'](_0x278871) + _0x3db275) % _0x561689 + _0x16b830), _0x3db275 = _0x3db275 + _0x40a681['charCodeAt'](_0x278871);
    }
    return _0x38a41d;
}
```

### 2. Decryption (command 2)

The encryption function is fully available in the source: The function is available to us in the Dev Tools console! The flag is the first entry of the table, as its the only hardcoded encrypted entry. All the others are computed on load. And here is the proof of concept. NETON{ encrypted with the function is equal to the first 6 letters of ciphertext. Now to just bruteforce the whole flag: var alphabet = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!_{}"; var ciphertext = "nUK< Documented artifact: FLAG: <REDACTED_FLAG>

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
