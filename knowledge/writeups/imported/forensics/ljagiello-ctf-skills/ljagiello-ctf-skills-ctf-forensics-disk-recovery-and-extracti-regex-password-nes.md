# CTF Forensics - Disk Recovery and Extraction Patterns - Regex-Password Nested Zip Chain with exrex (UTCTF 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1849EFDDD4AB4DB8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#regex-password-nested-zip-chain-with-exrex-utctf-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Outer zip contains a hint.txt (regex) and archive.zip; the regex enumerates the password set for the inner zip. Each extracted zip produces the next regex hint. Chain is deep (1000+ layers) so it must be scripted. exrex.generate(regex) materialises every string matching a regex, which is perfect for constrained password spaces.

## Concept

Apply the documented Regex-Password Nested Zip Chain with exrex (UTCTF 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented Regex-Password Nested Zip Chain with exrex (UTCTF 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Outer zip contains a hint.txt (regex) and archive.zip; the regex enumerates the password set for the inner zip. Each extracted zip produces the next regex hint. Chain is deep (1000
- Regex-Password Nested Zip Chain with exrex (UTCTF 2019)

## Tools

python, strings

## Phases

### analysis: Recognize Regex-Password Nested Zip Chain with exrex (UTCTF 2019)

Outer zip contains a hint.txt (regex) and archive.zip; the regex enumerates the password set for the inner zip. Each extracted zip produces the next regex hint. Chain is deep (1000+ layers) so it must be scripted. exrex.generate(regex) materialises every string matching a regex, which is perfect for constrained password spaces.

### exploitation: Regex-Password Nested Zip Chain with exrex (UTCTF 2019)

Apply the documented regex-password nested zip chain with exrex (utctf 2019) technique with challenge-specific parameters and inspect the result.

```python
import exrex, zipfile, os

hint = r'^  7  y  RU[A-Z]KKx2 R4\d[a-z]B  N$'
archive = 'RegularZips.zip'

for i in range(10000):
    candidates = list(exrex.generate(hint))
    out_dir = f'layer{i}'
    os.makedirs(out_dir, exist_ok=True)
    with zipfile.ZipFile(archive) as zf:
        for pw in candidates:
            try:
                zf.extractall(out_dir, pwd=
                <REDACTED_SECRET> pw={pw}')
                break
            except Exception:
                continue
        else:
            raise RuntimeError(f'no password matched regex at layer {i}')
    with open(os.path.join(out_dir, 'hint.txt')) as f:
        hint = f.read().strip()
    archive = os.path.join(out_dir, 'archive.zip')
    if not os.path.exists(archive):
        print('FLAG IN', out_dir)
        break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#regex-password-nested-zip-chain-with-exrex-utctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
