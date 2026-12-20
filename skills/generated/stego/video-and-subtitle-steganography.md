---
id: video-and-subtitle-steganography
name: Video and subtitle steganography
description: Container streams, frames, audio, subtitle tracks, attachments, and inter-frame differences.
category: stego
triggers: [video stego, subtitles, frames, video, subtitle, steganography]
tools: [ffmpeg, ffprobe]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-video-and-subtitle-steganography
source_type: technique
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [Aperi'Solve]
---
# Video and subtitle steganography

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-video-and-subtitle-steganography.json` (`TECH-E544759153937364`)
**Source validation:** `imported`

## When to use

- video stego
- subtitles
- frames

## Steps

### 1. Probe the container

List streams, subtitles, attachments, chapters, and metadata.

```bash
ffprobe -hide_banner video.mp4
```

**Expected:** A stream inventory.

### 2. Extract streams

Extract frames/audio/subtitles separately and apply image/audio techniques.

```bash
ffmpeg -i video.mp4 frames/%06d.png
ffmpeg -i video.mp4 audio.wav
```

**Expected:** Per-stream evidence.

### 3. Analyze temporal data

Check frame averaging/differences, palette changes, and appended bytes.

**Expected:** A hidden frame/bitstream.

### 4. Decode

Decode the payload and validate the flag.

**Expected:** Flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
