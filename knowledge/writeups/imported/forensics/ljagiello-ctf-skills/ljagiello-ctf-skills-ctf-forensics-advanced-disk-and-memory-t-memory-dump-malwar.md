# CTF Forensics - Advanced Disk and Memory Techniques - Memory Dump Malware Extraction + XOR (VuwCTF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A523990754F2211`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#memory-dump-malware-extraction-xor-vuwctf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Jellycat): Extract fake executable from Windows memory dump. Cipher: subtract 0x32, then XOR with cycling key (large multi-line string, e.g., ASCII art).

## Concept

Apply the documented Memory Dump Malware Extraction + XOR (VuwCTF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented Memory Dump Malware Extraction + XOR (VuwCTF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Jellycat): Extract fake executable from Windows memory dump. Cipher: subtract 0x32, then XOR with cycling key (large multi-line string, e.g., ASCII art).
- Memory Dump Malware Extraction + XOR (VuwCTF 2025)

## Tools

python, strings

## Phases

### analysis: Recognize Memory Dump Malware Extraction + XOR (VuwCTF 2025)

(Jellycat): Extract fake executable from Windows memory dump. Cipher: subtract 0x32, then XOR with cycling key (large multi-line string, e.g., ASCII art).

### exploitation: Memory Dump Malware Extraction + XOR (VuwCTF 2025)

Apply the documented memory dump malware extraction + xor (vuwctf 2025) technique with challenge-specific parameters and inspect the result.

```python
# Extract binary, find XOR key in data section
key = b"..."  # Large ASCII art string
cipher = open('extracted.bin', 'rb').read()
plaintext = bytes((b - 0x32) ^ key[i % len(key)] for i, b in enumerate(cipher))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#memory-dump-malware-extraction-xor-vuwctf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
