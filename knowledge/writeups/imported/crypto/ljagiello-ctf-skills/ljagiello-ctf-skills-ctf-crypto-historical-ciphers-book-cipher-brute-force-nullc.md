# CTF Crypto - Historical Ciphers - Book Cipher Brute Force (Nullcon 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7439D344FB853755`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/historical.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/historical.md#book-cipher-brute-force-nullcon-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Booking Key): Book cipher encodes password as list of "steps forward" in reference text.

## Concept

Apply the documented Book Cipher Brute Force (Nullcon 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Book Cipher Brute Force (Nullcon 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Booking Key): Book cipher encodes password as list of "steps forward" in reference text.
- Book Cipher Brute Force (Nullcon 2026)

## Tools

python

## Phases

### analysis: Recognize Book Cipher Brute Force (Nullcon 2026)

(Booking Key): Book cipher encodes password as list of "steps forward" in reference text.

### exploitation: Book Cipher Brute Force (Nullcon 2026)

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

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/historical.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/historical.md#book-cipher-brute-force-nullcon-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
