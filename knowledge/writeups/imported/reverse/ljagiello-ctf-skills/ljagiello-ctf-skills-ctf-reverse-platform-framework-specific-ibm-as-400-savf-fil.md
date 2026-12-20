# CTF Reverse - Platform & Framework-Specific Techniques - IBM AS/400 SAVF File EBCDIC Decoding (EKOPARTY 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8D9B74901C5118E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-platforms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#ibm-as400-savf-file-ebcdic-decoding-ekoparty-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

.

## Concept

Apply the documented IBM AS/400 SAVF File EBCDIC Decoding (EKOPARTY 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented IBM AS/400 SAVF File EBCDIC Decoding (EKOPARTY 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- .
- IBM AS/400 SAVF File EBCDIC Decoding (EKOPARTY 2017)

## Tools

python, file

## Phases

### analysis: Recognize IBM AS/400 SAVF File EBCDIC Decoding (EKOPARTY 2017)

.

### exploitation: IBM AS/400 SAVF File EBCDIC Decoding (EKOPARTY 2017)

Apply the documented ibm as/400 savf file ebcdic decoding (ekoparty 2017) technique with challenge-specific parameters and inspect the result.

```python
import codecs

with open('savefile.savf', 'rb') as f:
    data = f.read()

# Convert EBCDIC to ASCII
ascii_data = data.decode('cp500')  # cp500 is IBM EBCDIC International

# Filter: keep uppercase letters and underscores (flag charset)
flag_chars = [c for c in ascii_data if c.isupper() or c == '_']
# Or apply take-2-skip-2 pattern after decoding
flag = ''.join(ascii_data[i] for i in range(0, len(ascii_data), 4)
               if ascii_data[i].isupper() or ascii_data[i] == '_')
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-platforms.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#ibm-as400-savf-file-ebcdic-decoding-ekoparty-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
