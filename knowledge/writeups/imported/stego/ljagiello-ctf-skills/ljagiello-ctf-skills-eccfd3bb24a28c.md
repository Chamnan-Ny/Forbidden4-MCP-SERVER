# CTF Forensics - Advanced Steganography (Part 2) - High-Resolution SSTV Custom FM Demodulation (PlaidCTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-835D62E3E4C5EF6A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#high-resolution-sstv-custom-fm-demodulation-plaidctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When a WAV file contains an SSTV signal at higher-than-standard sample rate (e.g., 96kHz vs standard 2.3kHz bandwidth), standard SSTV decoders fail on the high-frequency content. Use custom FM demodulation.

## Concept

Apply the documented High-Resolution SSTV Custom FM Demodulation (PlaidCTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented High-Resolution SSTV Custom FM Demodulation (PlaidCTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- When a WAV file contains an SSTV signal at higher-than-standard sample rate (e.g., 96kHz vs standard 2.3kHz bandwidth), standard SSTV decoders fail on the high-frequency content. U
- High-Resolution SSTV Custom FM Demodulation (PlaidCTF 2017)

## Tools

python, file, numpy

## Phases

### analysis: Recognize High-Resolution SSTV Custom FM Demodulation (PlaidCTF 2017)

When a WAV file contains an SSTV signal at higher-than-standard sample rate (e.g., 96kHz vs standard 2.3kHz bandwidth), standard SSTV decoders fail on the high-frequency content. Use custom FM demodulation.

### exploitation: High-Resolution SSTV Custom FM Demodulation (PlaidCTF 2017)

Apply the documented high-resolution sstv custom fm demodulation (plaidctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Method 1: GNU Radio
# Hilbert Transform -> Quadrature Demod -> low-pass filter

# Method 2: Manual arccos + derivative (handles clipping)
import numpy as np
from scipy.io import wavfile

rate, data = wavfile.read('signal.wav')
# Normalize to [-1, 1]
data = data / np.max(np.abs(data))
# Clamp to valid arccos range
data = np.clip(data, -0.999, 0.999)
# Instantaneous frequency via arccos derivative
phase = np.arccos(data)
freq = np.diff(phase) * rate / (2 * np.pi)
# Map frequency to pixel intensity (1500-2300Hz typical SSTV range)
pixels = np.clip((freq - 1500) / 800 * 255, 0, 255).astype(np.uint8)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#high-resolution-sstv-custom-fm-demodulation-plaidctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
