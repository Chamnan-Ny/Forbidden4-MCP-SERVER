# WhereTheDreamStarts1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74945901B92E55D4`
> Repository: silly-lily/CTF-Writeups
> Original path: 2026_gaslightCTF/Crypto/WhereTheDreamStarts1/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_gaslightCTF/Crypto/WhereTheDreamStarts1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** 2026 GaslightCTF
**Difficulty:** 

## Description

This one's a classic. Can you understand the crypto from the maths? Challenge Files: encrypt.py, output.txt

## Concept

This one's a classic. Can you understand the crypto from the maths? Challenge Files: encrypt.py, output.txt

## Objective

Reproduce the documented solution for WhereTheDreamStarts1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Caesar Cipher Encryption
- Caesar Cipher Decryption
- Flag

## Tools

python

## Phases

### analysis: Caesar Cipher Encryption

Looking at the challenge files, encypt.py reads the flag and key, encrypts the flag, and prints the encrypted flag to output.txt. Looking at the encrypt() function, we see the flag is encrypted with Caesar Cipher using an unknown key K. First the letters in the flag are mapped to their letter index number, then the index is shifted forward by K (wrapping around when the shifted index is greater than or equal to 26), lastly the shifted index is mapped back to its corresponding letter:

```python
# encrypt.py encrypt()
pt = list(map(lambda x: ascii_lowercase.index(x), list(pt)))
ct = []
for x in pt:
    ct.append((x + K) % 26)

ct = list(map(lambda x: ascii_lowercase[x], ct))
ct = ''.join(ct)
return ct
```

**Expected:** output.

### exploitation: Caesar Cipher Decryption

We need to decrypt encrypted flag ct using the Caesar Cipher in order to recover the plaintext flag. First the letters in the encrypted flag are mapped to their letter index number, then the index is shifted back by K (wrapping around when the shifted index is less than or equal to 0), lastly the shifted index is mapped back to its corresponding letter:

```python
# soln.py decrypt()
pt = list(map(lambda x: ascii_lowercase.index(x), list(pt)))
ct = []
for x in pt:
    ct.append((x + K) % 26)

ct = list(map(lambda x: ascii_lowercase[x], ct))
ct = ''.join(ct)
return ct
```

### flag_recovery: Flag

<REDACTED_FLAG> The key K used to encrypt the flag is unknown. There are only 26 letters. By Euclid's division lemma for any integer key $K'$ we can rewrite $K' = 26n+K$ where $0 \leq K < 26$. Thus every single possible integer key $K'$ is equivalent to some $K \in \{0,1,...,25\}$, so searching $K=0$ through $25$ is sufficient: Looking at all the possible plaintext flags decrypted with $K \in \{0,1,...,25\}$, the one with $K=3$ stands out:

```python
# soln.py
for K in range(0,len(ascii_lowercase)):
        pt = decrypt(ct,K)
        print(f"{K}: {pt}")
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2026_gaslightCTF/Crypto/WhereTheDreamStarts1/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_gaslightCTF/Crypto/WhereTheDreamStarts1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
