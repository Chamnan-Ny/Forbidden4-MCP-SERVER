# You Scanned WHAT?!? — L3akCTF 2026 Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6ECF8D80D9E2A054`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/L3akCTF-2026/Forensics/l3akctf_2026_you_scanned_what.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/L3akCTF-2026/Forensics/l3akctf_2026_you_scanned_what.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Archive
**Difficulty:** 

## Description

CTF: L3akCTF 2026 Category: Forensics Author: JAGIC Flag: <REDACTED_FLAG>

## Concept

1. Parse each projection's light_values (Python list literal) into numpy arrays 2. Build sinogram (180×543) by center-padding each projection to the max detector count 3. Filtered back-projection — the standard CT reconstruction algorithm: Apply Ram-Lak ramp filter in frequency domain (|f| filter via FFT) Back-project each filtered projection onto the 2D image grid with linear interpolation 4. The raw sinogram values are already well-scaled (intensity ~18–166), so no Beer-Lambert normalization was needed

## Objective

Reproduce the documented solution for You Scanned WHAT?!? — L3akCTF 2026 Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit
- Flag

## Tools

python

## Phases

### exploitation: Exploit

Perform the documented Exploit step.

```python
# Core reconstruction (simplified)
sinogram = build_sinogram(projections)       # shape (180, 543)
filtered = ramp_filter(sinogram)             # Ram-Lak |f| filter via FFT
image = vectorized_backproject(filtered)     # Linear interpolation back-projection
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- CT scan data is just a sinogram: 1D projections at many angles, stored in a database
- Variable detector counts mean projections were cropped to non-empty regions — center-padding recovers the full field of view
- Filtered back-projection (ramp filter + BP) produces far sharper results than simple unfiltered BP
- Values in the sinogram were "light" (transmission) but already at the right scale for reconstruction — no Beer-Lambert needed
- The author likely used Python + scipy.ndimage.radon/iradon (or a custom implementation) to generate the sinogram from a source image (the L3akCTF mascot + flag text)

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/L3akCTF-2026/Forensics/l3akctf_2026_you_scanned_what.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/L3akCTF-2026/Forensics/l3akctf_2026_you_scanned_what.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
