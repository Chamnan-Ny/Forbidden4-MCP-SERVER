# OmniCTF 2026 Quals - UNcrackable Write-Up - Misc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-856F53CD32C1EBBE`
> Repository: CyberCoder-bit/OmniCTF-2026-Quals-Writeups
> Original path: misc/UNcrackable/UNcrackable.md
> Source: https://github.com/CyberCoder-bit/OmniCTF-2026-Quals-Writeups/blob/1f0eeda09dcb3497edb456b710fb264ef4d42cec/misc/UNcrackable/UNcrackable.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Algorithm: MD6-256 Mutated password: <REDACTED_SECRET> Flag: <REDACTED_FLAG>

## Concept

Algorithm: MD6-256 Mutated password: <REDACTED_SECRET> Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for OmniCTF 2026 Quals - UNcrackable Write-Up - Misc and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1:
- Step 2:
- Step 3:
- Step 3: (command 2)

## Tools

python, hashcat

## Phases

### analysis: Step 1:

First, we generate a mutated wordlist from rockyou.txt using mutate_bases.py and store the target using the following command:

```bash
python3 mutate_bases.py rockyou.txt > mutated_bases.txt
printf '%s\n' \
'fdec178d06a81b3b4ff199ca43082ab58b328cd799640ddac726b71fb0b3ebd0' \
target.txt
```

### analysis: Step 2:

Next, we use hashcat to crack the hash:

```bash
./hashcat.exe \
  -m 34600 \
  -a 6 \
  target.txt \
  mutated_bases.txt \
  '?d?d?d' \
  -O \
  -w 4 \
  -d 1,3 \
  --session uncrackable-win \
  --status \
  --status-timer 10
```

### analysis: Step 3:

We then recover the password: And calculate the sha256 hash of it: Flag: <REDACTED_FLAG>

```bash
./hashcat.exe -m 34600 target.txt --show | head -n1 | cut -d: -f2-
```

### analysis: Step 3: (command 2)

We then recover the password: And calculate the sha256 hash of it: Flag: <REDACTED_FLAG>

```bash
echo -n 'Gm@r$d3N667' | sha256sum
```

## Source

- Repository: `CyberCoder-bit/OmniCTF-2026-Quals-Writeups`
- Path: `misc/UNcrackable/UNcrackable.md`
- Commit: `1f0eeda09dcb3497edb456b710fb264ef4d42cec`
- URL: https://github.com/CyberCoder-bit/OmniCTF-2026-Quals-Writeups/blob/1f0eeda09dcb3497edb456b710fb264ef4d42cec/misc/UNcrackable/UNcrackable.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
