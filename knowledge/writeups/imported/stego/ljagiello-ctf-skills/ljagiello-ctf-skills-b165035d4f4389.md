# CTF Forensics - Advanced Steganography (Part 2) - ANSI Escape Code Steganography in Network Capture (Square CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-78B536320AA9EC07`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#ansi-escape-code-steganography-in-network-capture-square-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

s to recognize: \x1b[m — color/attribute codes \x1b[;H — cursor position \x1b[A/B/C/D — cursor movement (up/down/right/left)

## Concept

Apply the documented ANSI Escape Code Steganography in Network Capture (Square CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented ANSI Escape Code Steganography in Network Capture (Square CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- s to recognize: \x1b[m — color/attribute codes \x1b[;H — cursor position \x1b[A/B/C/D — cursor movement (up/down/right/left)
- ANSI Escape Code Steganography in Network Capture (Square CTF 2017)

## Tools

strings, tshark

## Phases

### analysis: Recognize ANSI Escape Code Steganography in Network Capture (Square CTF 2017)

s to recognize: \x1b[m — color/attribute codes \x1b[;H — cursor position \x1b[A/B/C/D — cursor movement (up/down/right/left)

### exploitation: ANSI Escape Code Steganography in Network Capture (Square CTF 2017)

Apply the documented ansi escape code steganography in network capture (square ctf 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Extract raw TCP stream payload
tshark -r capture.pcap -q -z "follow,tcp,raw,0" | \
  tail -n +7 | tr -d '\n' | xxd -r -p > stream.bin

# Render ANSI escape codes (simplest approach)
more stream.bin
# or
cat stream.bin | less -r

# Alternative: extract data field directly
tshark -r capture.pcap -T fields -e data | xxd -r -p | more
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#ansi-escape-code-steganography-in-network-capture-square-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
