---
id: ctf-forensics-advanced-steganography-multi-track-audio-differential-subtraction-ehax-2026
name: CTF Forensics - Advanced Steganography - Multi-Track Audio Differential Subtraction (EHAX 2026)
description: (Penguin): MKV/video file with two nearly-identical audio tracks. Hidden data is embedded as a tiny difference between the tracks, invisible when listening to either individually.
category: stego
triggers: [multi-track audio differential subtraction ehax 2026, audio_steganography, steganography, ctf, forensics, advanced, multi-track, audio, differential, subtraction]
tools: [file]
artifacts: [.png]
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: ljagiello-ctf-skills-35f6f6852b5912
source_type: technique
version: 1.0.0
level: advanced
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Forensics - Advanced Steganography - Multi-Track Audio Differential Subtraction (EHAX 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-35f6f6852b5912.json` (`TECH-15026CB85627DE3F`)
**Source validation:** `imported`

## When to use

- Multi-Track Audio Differential Subtraction (EHAX 2026)
- audio_steganography
- steganography

## Steps

### 1. Recognize Multi-Track Audio Differential Subtraction (EHAX 2026)

(Penguin): MKV/video file with two nearly-identical audio tracks. Hidden data is embedded as a tiny difference between the tracks, invisible when listening to either individually.

### 2. Multi-Track Audio Differential Subtraction (EHAX 2026)

Apply the documented multi-track audio differential subtraction (ehax 2026) technique with challenge-specific parameters and inspect the result.

```bash
# 1. Extract both audio tracks
ffmpeg -i challenge.mkv -map 0:a:0 -c copy track0.flac
ffmpeg -i challenge.mkv -map 0:a:1 -c copy track1.flac

# 2. Convert to WAV for processing
ffmpeg -i track0.flac track0.wav
ffmpeg -i track1.flac track1.wav

# 3. Subtract: invert one track and mix (cancels shared content)
sox -m track0.wav "|sox track1.wav -p vol -1" diff.wav

# 4. Normalize the difference signal
sox diff.wav diff_norm.wav gain -n -3

# 5. Generate spectrogram to read the flag
sox diff_norm.wav -n spectrogram -o spectrogram.png -X 2000 -Y 1000 -z 100 -h

# 6. Optional: filter to isolate flag frequency range
sox diff_norm.wav filtered.wav sinc 5000-12000
sox filtered.wav -n spectrogram -o filtered_spec.png -X 2000 -Y 1000 -z 100 -h
```

## Placeholders to review

`WAV`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
