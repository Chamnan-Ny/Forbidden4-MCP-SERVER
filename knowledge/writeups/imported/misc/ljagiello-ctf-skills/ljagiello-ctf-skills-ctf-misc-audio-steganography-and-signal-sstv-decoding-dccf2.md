# CTF Misc - Audio Steganography and Signal Analysis - SSTV Decoding

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C63FDAADEC95FBE`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/audio.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/audio.md#sstv-decoding
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Audio file is a Slow Scan Television (SSTV) transmission — an image encoded as frequency-modulated audio tones, commonly used in amateur radio and CTF challenges.

## Concept

Apply the documented SSTV Decoding technique when a challenge shows the same pattern.

## Objective

Apply the documented SSTV Decoding technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Audio file is a Slow Scan Television (SSTV) transmission — an image encoded as frequency-modulated audio tones, commonly used in amateur radio and CTF challenges.
- SSTV Decoding

## Tools

file

## Phases

### analysis: Recognize SSTV Decoding

Audio file is a Slow Scan Television (SSTV) transmission — an image encoded as frequency-modulated audio tones, commonly used in amateur radio and CTF challenges.

### exploitation: SSTV Decoding

Apply the documented sstv decoding technique with challenge-specific parameters and inspect the result.

```bash
# Launch qsstv GUI — play audio through system output and use pulseaudio loopback
qsstv

# Alternative: pipe WAV file directly via virtual audio cable
# Use pavucontrol to route audio output to qsstv input
paplay audio.wav &
qsstv
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/audio.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/audio.md#sstv-decoding

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
