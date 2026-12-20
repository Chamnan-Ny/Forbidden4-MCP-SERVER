# 99 — PINK+ CTF 2026 (Crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05D5BFE5887720A3`
> Repository: skypxnr/pink-plus-2026-writeups
> Original path: crypto/99.md
> Source: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/crypto/99.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

1. The hint is hex with every byte bit-flipped (XOR 0xFF). It decodes to https://github.com/QWERTZexe/QWERTZ-99, the repo of the cipher used by the challenge. 2. pink.qmap is the cipher's substitution table (character to 3-digit number). secure.png is a 25×25 noise image that stores the ciphertext, and the repo's img.py decodes it. 3. The decoded number ends with -98, which means it is *salted with a password*. The salt is multiplicative, so the password can be recovered by checking which character codes divide the number. 4. The password is 13371337. Dividing it out and mapping the 3-digit chunks back through the qmap gives the message and the flag.

## Concept

1. The hint is hex with every byte bit-flipped (XOR 0xFF). It decodes to https://github.com/QWERTZexe/QWERTZ-99, the repo of the cipher used by the challenge. 2. pink.qmap is the cipher's substitution table (character to 3-digit number). secure.png is a 25×25 noise image that stores the ciphertext, and the repo's img.py decodes it. 3. The decoded number ends with -98, which means it is *salted with a password*. The salt is multiplicative, so the password can be recovered by checking which character codes divide the number. 4. The password is 13371337. Dividing it out and mapping the 3-digit chunks back through the qmap gives the message and the flag.

## Objective

Reproduce the documented solution for 99 — PINK+ CTF 2026 (Crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The hint
- 2. Understanding the `.qmap` file
- 3. Understanding `secure.png
- 4. The salt

## Tools

python, file, git

## Phases

### analysis: 1. The hint

The first bytes 97 8b 8b 8f 8c flip to 68 74 74 70 73, which is https, so the whole string is a bitwise NOT of an ASCII URL.

```python
h = "978b8b8f8cc5d0d098968b978a9dd19c9092d0aea8baadaba59a879ad0aea8baadaba5d2c6c6"
print(bytes(b ^ 0xFF for b in bytes.fromhex(h)))
# b'https://github.com/QWERTZexe/QWERTZ-99'
```

### analysis: 2. Understanding the `.qmap` file

{c:3} means every character is encoded as a 3-digit number. Each (ord|code) pair maps a character code to a unique code in 100..998. For example P (80) → 727, I → 565, N → 179, K → 407, { → 962. The map is a random permutation, so it is a plain substitution that only works with the right qmap file. Encoding a message means concatenating the codes into one big decimal number. The repo then optionally salts it with a password (see below) and hides the number in an image.

**Expected:** [QMAP]{c:3}{s:1}(32|223)(33|182)(34|734)(35|973)...

### analysis: 3. Understanding `secure.png`

The image is 25×25 RGBA and looks like pure noise. Each pixel is really two bytes stored redundantly, with a few counts of noise on top. Even and odd pixels pair their channels differently (R≈G, B≈A versus R≈A, G≈B). The repo's img.py implements the decoder: The result is a long decimal number with a -98 suffix. In the QWERTZ-99 scheme, the suffix means "salted with a password" (99 marks "no password").

```python
import img
s = img.decode_image("secure.png")
# '5013871940811987917117653859100900183928...-98'
```

**Expected:** The result is a long decimal number with a -98 suffix.

### analysis: 4. The salt

Reading the repo's main.py, the password is turned into a number: Without the password the decoded integer N is useless, but the product part makes it breakable: N = message * concat * product, so the product of the password's character codes must divide N. Only a handful of characters have a code that divides N. For ASCII these were + 1 2 3 7 U V m p u. A depth-first search over passwords built from those characters, where the running product must keep dividing N, prunes the search space to alm

Documented artifact:
pw(p) = int( concat(code(c) for c in p) ) * product( code(c) for c in p )
salted = encoded_int * pw(p)

### exploitation: Solver

Result: the password is 13371337.

```python
import re, sys
sys.set_int_max_str_digits(0)
sys.path.insert(0, "QWERTZ-99")          # git clone https://github.com/QWERTZexe/QWERTZ-99
import img

M = {chr(int(o)): m for o, m in re.findall(r"\((\d+)\|(\d+)\)", open("pink.qmap").read())}
inv = {v: k for k, v in M.items()}

s = img.decode_image("secure.png")
assert s.endswith("-98")                 # salted
N = int(s[:-3])

def pw(p):
    pre = int("".join(M[c] for c in p))
    for c in p:
        pre *= int(M[c])
    return pre

# only characters whose code divides N can be in the password
cs = [c for c in M if N % int(M[c]) == 0 and ord(c) = 14:
        return
    for c in cs:
        v = prod * int(M[c])
        if N % v == 0:
            dfs(p + c, v)

dfs("", 1)
```

### flag_recovery: Flag

("NiNeTy NiNe QwErTz Es" = *99 QWERTZ ES*.)

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- A multiplicative password "salt" leaks information: the factors of the password's codes must divide the ciphertext, so you can search characters by divisibility instead of brute-forcing.
- Always check the hint for trivial encodings (here, a bitwise NOT) and look for the author's public repo when a challenge uses a custom format.

## Source

- Repository: `skypxnr/pink-plus-2026-writeups`
- Path: `crypto/99.md`
- Commit: `a458e02e203cd2520c62096ad61750a10c2abf16`
- URL: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/crypto/99.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
