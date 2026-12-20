---
id: ctf-forensics-advanced-steganography-dtmf-audio-decoding
name: CTF Forensics - Advanced Steganography - DTMF Audio Decoding
description: (Phone Home): Audio file contains phone dialing tones encoding data.
category: stego
triggers: [dtmf audio decoding, audio_steganography, steganography, ctf, forensics, advanced, dtmf, audio, decoding]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-34d7d71184b74a
source_type: technique
version: 1.0.0
level: advanced
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Forensics - Advanced Steganography - DTMF Audio Decoding

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-34d7d71184b74a.json` (`TECH-96ABA85409D0B66D`)
**Source validation:** `tested`

## When to use

- DTMF Audio Decoding
- audio_steganography
- steganography

## Steps

### 1. Recognize DTMF Audio Decoding

(Phone Home): Audio file contains phone dialing tones encoding data.

### 2. DTMF Audio Decoding

Apply the documented dtmf audio decoding technique with challenge-specific parameters and inspect the result.

```bash
# Decode DTMF tones
sox phonehome.wav -t raw -r 22050 -e signed-integer -b 16 -c 1 - | \
    multimon-ng -t raw -a DTMF -
```

### 3. DTMF Audio Decoding (implementation 2)

Apply the documented dtmf audio decoding technique with challenge-specific parameters and inspect the result.

```python
# Convert octal groups to ASCII
octal_groups = ["115", "145", "164", "141"]  # M, e, t, a
flag = ''.join(chr(int(g, 8)) for g in octal_groups)
```

## Placeholders to review

`DTMF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
