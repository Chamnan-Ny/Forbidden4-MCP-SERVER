# CTF Crypto - Classic Ciphers - Two-Byte Nibble Reassembly with Random Padding (Trend Micro 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48AC3A9DBE818378`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#two-byte-nibble-reassembly-with-random-padding-trend-micro-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Custom encoding outputs two bytes for every input byte, where each input byte is split into high and low nibbles, and each nibble is padded with a random high nibble. Recover the original by masking low nibbles and recombining.

## Concept

Apply the documented Two-Byte Nibble Reassembly with Random Padding (Trend Micro 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Two-Byte Nibble Reassembly with Random Padding (Trend Micro 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Custom encoding outputs two bytes for every input byte, where each input byte is split into high and low nibbles, and each nibble is padded with a random high nibble. Recover the o
- Two-Byte Nibble Reassembly with Random Padding (Trend Micro 2018)

## Tools

python

## Phases

### analysis: Recognize Two-Byte Nibble Reassembly with Random Padding (Trend Micro 2018)

Custom encoding outputs two bytes for every input byte, where each input byte is split into high and low nibbles, and each nibble is padded with a random high nibble. Recover the original by masking low nibbles and recombining.

### exploitation: Two-Byte Nibble Reassembly with Random Padding (Trend Micro 2018)

Apply the documented two-byte nibble reassembly with random padding (trend micro 2018) technique with challenge-specific parameters and inspect the result.

```python
def decode(src):
    return bytes(((src[2*i] & 0xf) << 4) | (src[2*i+1] & 0xf)
                 for i in range(len(src)//2))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#two-byte-nibble-reassembly-with-random-padding-trend-micro-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
