# MultiCode

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7D7550240F357B3`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: General Skills/multicode.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/multicode.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

We intercepted a suspiciously encoded message, but it’s clearly hiding a flag. No encryption, just multiple layers of obfuscation. The challenge provides a file containing an encoded message that must be decoded step-by-step to reveal the flag.

## Concept

Opening the provided file shows the following string: The trailing = strongly suggests that the string is Base64 encoded.

## Objective

Reproduce the documented solution for MultiCode and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Step 1 — Base64 Decode
- Step 2 — Hex Decode
- Step 3 — URL Decode

## Tools

python, file

## Phases

### analysis: Initial Analysis

Opening the provided file shows the following string: The trailing = strongly suggests that the string is Base64 encoded.

Documented artifact:
NjM3NjcwNjI1MDQ3NTMyNTM3NDI2MTcyNjY2NzcyNzE1ZjcyNjE3MDMwNzE3NjYxNzQ1ZjM2MzY2ZjM1MzQzMjM1MzcyNTM3NDQ=

**Expected:** shows the following string: The trailing = strongly suggests that the string is Base64 encoded.

### exploitation: Step 1 — Base64 Decode

Decode the string: Result: This output consists only of hexadecimal characters.

```bash
echo NjM3NjcwNjI1MDQ3NTMyNTM3NDI2MTcyNjY2NzcyNzE1ZjcyNjE3MDMwNzE3NjYxNzQ1ZjM2MzY2ZjM1MzQzMjM1MzcyNTM3NDQ= | base64 -d
```

**Expected:** 637670625047532537426172666772715f72617030717661745f36366f3534323537253744

### exploitation: Step 2 — Hex Decode

Convert the hexadecimal string to ASCII: Result: This looks like a URL-encoded string.

```bash
echo 637670625047532537426172666772715f72617030717661745f36366f3534323537253744 | xxd -r -p
```

**Expected:** cvpbPGS%7Barfgrq_rap0qvat_66o54257%7D

### exploitation: Step 3 — URL Decode

Decode the percent-encoded characters: Result: The prefix cvpbPGS is a common hint that ROT13 was applied, since it decodes to picoCTF.

```bash
python3 -c "import urllib.parse; print(urllib.parse.unquote('cvpbPGS%7Barfgrq_rap0qvat_66o54257%7D'))"
```

### exploitation: Step 3 — URL Decode (command 2)

Decode the percent-encoded characters: Result: The prefix cvpbPGS is a common hint that ROT13 was applied, since it decodes to picoCTF.

Documented artifact:
<REDACTED_FLAG>

### analysis: Step 4 — ROT13

Apply ROT13 to decode the text: Result:

```bash
echo <REDACTED_FLAG> | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

### analysis: Step 4 — ROT13 (command 2)

Apply ROT13 to decode the text: Result:

Documented artifact:
<REDACTED_FLAG>

### analysis: Key Takeaways

Many CTF challenges use multiple layers of encoding Recognizing common encodings speeds up solving: Base64 Hex URL encoding ROT13 The string cvpbPGS is often a hint that ROT13 → picoCTF

## Lessons Learned

- Many CTF challenges use multiple layers of encoding
- Recognizing common encodings speeds up solving:
- Base64
- Hex
- URL encoding
- ROT13
- The string cvpbPGS is often a hint that ROT13 → picoCTF

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `General Skills/multicode.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/multicode.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
