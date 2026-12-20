# CTF Forensics - Advanced Disk and Memory Techniques - WordPerfect Macro XOR Extraction (srdnlenCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2EA8F80D0AC03DAB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#wordperfect-macro-xor-extraction-srdnlenctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Trilogy of Death Vol I: Corel): Corel Linux disk image containing WordPerfect macro file (fc.wcm) with XOR-encrypted byte arrays.

## Concept

Apply the documented WordPerfect Macro XOR Extraction (srdnlenCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented WordPerfect Macro XOR Extraction (srdnlenCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Trilogy of Death Vol I: Corel): Corel Linux disk image containing WordPerfect macro file (fc.wcm) with XOR-encrypted byte arrays.
- WordPerfect Macro XOR Extraction (srdnlenCTF 2026)

## Tools

python, file

## Phases

### analysis: Recognize WordPerfect Macro XOR Extraction (srdnlenCTF 2026)

(Trilogy of Death Vol I: Corel): Corel Linux disk image containing WordPerfect macro file (fc.wcm) with XOR-encrypted byte arrays.

### exploitation: WordPerfect Macro XOR Extraction (srdnlenCTF 2026)

Apply the documented wordperfect macro xor extraction (srdnlenctf 2026) technique with challenge-specific parameters and inspect the result.

```python
import string

docbody = [206, 56, 8, 128, 209, 47, 2, 149, ...]  # encrypted bytes from macro
allowed = set(map(ord, string.ascii_lowercase + string.digits + "_{}"))

# Find valid key bytes independently for each position mod 4
cands = []
for j in range(4):
    good = []
    for k in range(256):
        if all((docbody[i] ^ k) in allowed for i in range(j, len(docbody), 4)):
            good.append(k)
    cands.append(good)

# Try all combinations (usually very few candidates per position)
for k0 in cands[0]:
    for k1 in cands[1]:
        for k2 in cands[2]:
            for k3 in cands[3]:
                key = [k0, k1, k2, k3]
                pt = ''.join(chr(c ^ key[i % 4]) for i, c in enumerate(docbody))
                if pt.startswith("srd") and pt.endswith("}"):
                    print(pt)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#wordperfect-macro-xor-extraction-srdnlenctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
