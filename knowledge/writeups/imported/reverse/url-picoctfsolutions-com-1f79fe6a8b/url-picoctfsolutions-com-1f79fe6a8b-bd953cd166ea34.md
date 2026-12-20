# bloat.py picoCTF 2022 Solution - picoctf 2022 bloat py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2F55B347D6A00DE`
> Repository: url/picoctfsolutions-com-1f79fe6a8b
> Original path: https://picoctfsolutions.com/picoctf-2022-bloat-py
> Source: https://picoctfsolutions.com/picoctf-2022-bloat-py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The provided Python script (bloat.flag.py) hides logic behind an array of printable characters before requesting a password to decrypt flag.txt.enc. Deobfuscate the script to recover the password, then run it to reveal the flag.

## Concept

The provided Python script (bloat.flag.py) hides logic behind an array of printable characters before requesting a password to decrypt flag.txt.enc. Deobfuscate the script to recover the password, then run it to reveal the flag.

## Objective

Apply the documented picoctf 2022 bloat py technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The provided Python script (bloat.flag.py) hides logic behind an array of printable characters before requesting a password to decrypt flag.txt.enc. Deobfuscate the script to recov
- picoctf 2022 bloat py

## Tools

wget, python, file

## Phases

### analysis: Recognize picoctf 2022 bloat py

The provided Python script (bloat.flag.py) hides logic behind an array of printable characters before requesting a password to decrypt flag.txt.enc. Deobfuscate the script to recover the password, then run it to reveal the flag.

### exploitation: picoctf 2022 bloat py

Apply the documented picoctf 2022 bloat py technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c/103/bloat.flag.py
```

### analysis: picoctf 2022 bloat py (implementation 2)

Apply the documented picoctf 2022 bloat py technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c/103/flag.txt.enc
```

### analysis: picoctf 2022 bloat py (implementation 3)

Apply the documented picoctf 2022 bloat py technique with challenge-specific parameters and inspect the result.

```bash
python3 bloat.flag.py
```

## Source

- Repository: `url/picoctfsolutions-com-1f79fe6a8b`
- Path: `https://picoctfsolutions.com/picoctf-2022-bloat-py`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-bloat-py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
