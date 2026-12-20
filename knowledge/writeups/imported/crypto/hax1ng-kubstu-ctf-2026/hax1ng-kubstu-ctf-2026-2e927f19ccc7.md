# AES Is Secure, Right?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F4D5443CC3E45C09`
> Repository: hax1ng/KubSTU-CTF-2026
> Original path: crypto/aes-is-secure-right/README.md
> Source: https://github.com/hax1ng/KubSTU-CTF-2026/blob/2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e/crypto/aes-is-secure-right/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** KubSTU CTF 2026
**Difficulty:** 

## Description

A KubSTU capybara locked down the computer lab and keeps waving an infosec certificate around: everything's encrypted with a "proper algorithm," nothing to see here. The algorithm really is fine — it's everything built *around* it that's the problem. The source of her little project turned up on a department machine. Prove the certificate was handed out too early.

## Concept

Reproduce the documented solution for AES Is Secure, Right? and recover the flag.

## Objective

Reproduce the documented solution for AES Is Secure, Right? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

python

## Phases

### exploitation: Exploitation

solve.py encapsulates the inverse transform and sweeps the hinted range: PIN 2785 pops out a coherent certificate text that states it was *revoked*, with the flag sitting in its reason field.

```python
def decrypt(ciphertext, pin):
    key = sha256(pin.encode()).digest()[:16]
    aes = AES.new(key, AES.MODE_ECB)
    blocks = [aes.decrypt(ciphertext[i:i+16]) for i in range(0, len(ciphertext), 16)]
    blocks.reverse()                      # undo the reversal
    shift = sum(map(int, pin)) % len(blocks)
    if shift:
        blocks = blocks[-shift:] + blocks[:-shift]   # undo the left rotation
    ...                                   # then strip the k-byte padding
```

### exploitation: Exploitation (command 2)

solve.py encapsulates the inverse transform and sweeps the hinted range: PIN 2785 pops out a coherent certificate text that states it was *revoked*, with the flag sitting in its reason field.

```python
for number in range(2000, 3000):          # hint: PIN starts with 2
    plaintext = decrypt(ciphertext, str(number))
    if FLAG_RE.search(plaintext):
        ...
```

## Lessons Learned

- A strong primitive means nothing if the key comes from a 1,000-value PIN — attack the key derivation, not the cipher.
- Custom "scrambling" (rotate + reverse + padding) is fully reversible once you read the source; it adds zero security.
- When a hint narrows a brute-force space this hard, just script the inverse transform and sweep.

## Source

- Repository: `hax1ng/KubSTU-CTF-2026`
- Path: `crypto/aes-is-secure-right/README.md`
- Commit: `2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e`
- URL: https://github.com/hax1ng/KubSTU-CTF-2026/blob/2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e/crypto/aes-is-secure-right/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
