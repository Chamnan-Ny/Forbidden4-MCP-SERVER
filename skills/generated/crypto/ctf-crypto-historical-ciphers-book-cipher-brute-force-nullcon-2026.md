---
id: ctf-crypto-historical-ciphers-book-cipher-brute-force-nullcon-2026
name: CTF Crypto - Historical Ciphers - Book Cipher Brute Force (Nullcon 2026)
description: (Booking Key): Book cipher encodes password as list of "steps forward" in reference text.
category: crypto
triggers: [book cipher brute force nullcon 2026, general, crypto, ctf, historical, ciphers, book, cipher, brute, force]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-historical-ciphers-book-cipher-brute-force-nullc
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Historical Ciphers - Book Cipher Brute Force (Nullcon 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-historical-ciphers-book-cipher-brute-force-nullcon-2026-2c3b8fd.json` (`TECH-7439D344FB853755`)
**Source validation:** `tested`

## When to use

- Book Cipher Brute Force (Nullcon 2026)
- general
- crypto

## Steps

### 1. Recognize Book Cipher Brute Force (Nullcon 2026)

(Booking Key): Book cipher encodes password as list of "steps forward" in reference text.

### 2. Book Cipher Brute Force (Nullcon 2026)

Apply the documented book cipher brute force (nullcon 2026) technique with challenge-specific parameters and inspect the result.

```python
def decode_book_cipher(cipher_distances, book_text, valid_chars):
    """Brute-force starting position; filter by charset."""
    candidates = []
    for start_key in range(len(book_text)):
        pos = start_key
        password = []
        valid = True
        for dist in cipher_distances:
            pos = (pos + dist) % len(book_text)
            ch = book_text[pos]
            if ch not in valid_chars:
                valid = False
                break
            password.append(ch)
        if valid:
            candidates.append((start_key, ''.join(password)))
    return candidates  # Typically 3-4 candidates out of ~56k positions
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
