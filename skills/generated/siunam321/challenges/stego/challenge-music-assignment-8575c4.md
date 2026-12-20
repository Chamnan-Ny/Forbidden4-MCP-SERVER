---
id: challenge-music-assignment-8575c4
name: Music assignment
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: stego
triggers: [music assignment, audio_steganography, vu cyberthon 2023, music, assignment]
tools: [file]
artifacts: [.zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-31799b852d5f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [audacity]
---
# Music assignment

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-31799b852d5f.json` (`TECH-97379260B67BAB2C`)
**Source validation:** `imported`

## When to use

- Music assignment
- audio_steganography
- VU Cyberthon 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: We can open it in firefox: Hmm... Nothing weird? Let's view the source page: The bit.ly link looks sussy: It's a google drive shared file! Let's download it! It's a WAV sound file. If we open it in Audacity and listen it, you'll find that it's a morse code: We can go to an online tool to decode it: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Steganography/Music-assignment)-[2023.02.25|18:58:17(HKT)]
└> file Music_assignment.zip
Music_assignment.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Steganography/Music-assignment)-[2023.02.25|18:58:18(HKT)]
└> unzip Music_assignment.zip
Archive:  Music_assignment.zip
  inflating: VU Cyberthon 2023.html
```

**Expected:** [...]

### 2. Find the flag (command 2)

In this challenge, we can download a file: We can open it in firefox: Hmm... Nothing weird? Let's view the source page: The bit.ly link looks sussy: It's a google drive shared file! Let's download it! It's a WAV sound file. If we open it in Audacity and listen it, you'll find that it's a morse code: We can go to an online tool to decode it: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Steganography/Music-assignment)-[2023.02.25|18:58:21(HKT)]
└> firefox VU\ Cyberthon\ 2023.html
```

**Expected:** [...]

### 3. Find the flag (command 3)

In this challenge, we can download a file: We can open it in firefox: Hmm... Nothing weird? Let's view the source page: The bit.ly link looks sussy: It's a google drive shared file! Let's download it! It's a WAV sound file. If we open it in Audacity and listen it, you'll find that it's a morse code: We can go to an online tool to decode it: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Steganography/Music-assignment)-[2023.02.25|18:58:32(HKT)]
└> file CT-Instrument-23.wav
CT-Instrument-23.wav: RIFF (little-endian) data, WAVE audio, Microsoft PCM, 8 bit, mono 11050 Hz
```

**Expected:** [...]

## Placeholders to review

`HKT`, `RIFF`, `WAVE`, `PCM`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
