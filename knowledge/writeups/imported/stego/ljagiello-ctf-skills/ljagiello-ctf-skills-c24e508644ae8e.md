# CTF Forensics - Advanced Steganography (Part 2) - PDF Cross-Reference Table Covert Channel (SEC-T CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96E4C6B2B73D4FD6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#pdf-cross-reference-table-covert-channel-sec-t-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

PDF xref table entries normally use generation number 0 (live objects) or 65535 (free/deleted). Non-standard generation numbers encode data: read each non-zero, non-65535 generation number in order, interpret as hex -> ASCII characters (may need to reverse the string).

## Concept

Apply the documented PDF Cross-Reference Table Covert Channel (SEC-T CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented PDF Cross-Reference Table Covert Channel (SEC-T CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- PDF xref table entries normally use generation number 0 (live objects) or 65535 (free/deleted). Non-standard generation numbers encode data: read each non-zero, non-65535 generatio
- PDF Cross-Reference Table Covert Channel (SEC-T CTF 2017)

## Tools

python

## Phases

### analysis: Recognize PDF Cross-Reference Table Covert Channel (SEC-T CTF 2017)

PDF xref table entries normally use generation number 0 (live objects) or 65535 (free/deleted). Non-standard generation numbers encode data: read each non-zero, non-65535 generation number in order, interpret as hex -> ASCII characters (may need to reverse the string).

### exploitation: PDF Cross-Reference Table Covert Channel (SEC-T CTF 2017)

Apply the documented pdf cross-reference table covert channel (sec-t ctf 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Inspect raw xref entries with pdf-parser.py
python pdf-parser.py --stats suspicious.pdf
python pdf-parser.py --type /XRef suspicious.pdf

# Or read the raw xref table directly
python3 -c "
with open('suspicious.pdf', 'rb') as f:
    data = f.read().decode('latin-1')

# Find xref section
xref_idx = data.rfind('xref')
xref_section = data[xref_idx:xref_idx+2000]
gen_numbers = []
for line in xref_section.splitlines():
    parts = line.split()
    if len(parts) == 3 and parts[2] in ('n', 'f'):
        gen = int(parts[1])
        if gen not in (0, 65535):
            gen_numbers.append(gen)

# Convert hex values to ASCII
flag = bytes.fromhex(''.join(f'{g:02x}' for g in gen_numbers)).decode()
print(flag)
# Also try reversed: print(flag[::-1])
"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#pdf-cross-reference-table-covert-channel-sec-t-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
