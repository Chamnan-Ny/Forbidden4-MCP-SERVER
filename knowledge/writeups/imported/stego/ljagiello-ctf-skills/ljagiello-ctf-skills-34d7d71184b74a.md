# CTF Forensics - Advanced Steganography - DTMF Audio Decoding

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96ABA85409D0B66D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#dtmf-audio-decoding
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Phone Home): Audio file contains phone dialing tones encoding data.

## Concept

Apply the documented DTMF Audio Decoding technique when a challenge shows the same pattern.

## Objective

Apply the documented DTMF Audio Decoding technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (Phone Home): Audio file contains phone dialing tones encoding data.
- DTMF Audio Decoding

## Tools

python, file

## Phases

### analysis: Recognize DTMF Audio Decoding

(Phone Home): Audio file contains phone dialing tones encoding data.

### exploitation: DTMF Audio Decoding

Apply the documented dtmf audio decoding technique with challenge-specific parameters and inspect the result.

```bash
# Decode DTMF tones
sox phonehome.wav -t raw -r 22050 -e signed-integer -b 16 -c 1 - | \
    multimon-ng -t raw -a DTMF -
```

### analysis: DTMF Audio Decoding (implementation 2)

Apply the documented dtmf audio decoding technique with challenge-specific parameters and inspect the result.

```python
# Convert octal groups to ASCII
octal_groups = ["115", "145", "164", "141"]  # M, e, t, a
flag = ''.join(chr(int(g, 8)) for g in octal_groups)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#dtmf-audio-decoding

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
