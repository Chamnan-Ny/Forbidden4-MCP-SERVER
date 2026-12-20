# CTF Crypto - Classic Ciphers - Flag Semaphore Photo Decoding (DefCamp CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A45B619D3DAE38A1`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#flag-semaphore-photo-decoding-defcamp-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Challenge provides photos of a person holding flags in fixed positions. Map each pose to a letter using the standard flag semaphore chart (8 compass directions × 2 arms = ~32 letters). Two special poses — J (shift to "letters") and # (shift to "numbers") — switch between modes; maintain a mode flag while decoding.

## Concept

Apply the documented Flag Semaphore Photo Decoding (DefCamp CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Flag Semaphore Photo Decoding (DefCamp CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Challenge provides photos of a person holding flags in fixed positions. Map each pose to a letter using the standard flag semaphore chart (8 compass directions × 2 arms = ~32 lette
- Flag Semaphore Photo Decoding (DefCamp CTF 2018)

## Tools

python

## Phases

### analysis: Recognize Flag Semaphore Photo Decoding (DefCamp CTF 2018)

Challenge provides photos of a person holding flags in fixed positions. Map each pose to a letter using the standard flag semaphore chart (8 compass directions × 2 arms = ~32 letters). Two special poses — J (shift to "letters") and # (shift to "numbers") — switch between modes; maintain a mode flag while decoding.

### exploitation: Flag Semaphore Photo Decoding (DefCamp CTF 2018)

Apply the documented flag semaphore photo decoding (defcamp ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
SEMAPHORE = {
    ('NW','N'): 'A', ('NW','NE'): 'B', ('NW','E'): 'C', ('NW','SE'): 'D',
    # ... full table on Wikipedia
    ('N','NE'):  'J',  # letters shift
    ('NE','SE'): '#',  # numbers shift
}
letters = [SEMAPHORE[pose] for pose in pose_sequence]
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#flag-semaphore-photo-decoding-defcamp-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
