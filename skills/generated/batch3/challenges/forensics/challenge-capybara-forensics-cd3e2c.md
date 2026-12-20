---
id: challenge-capybara-forensics-cd3e2c
name: Capybara, (forensics)
description: strings gives us the text audio.wavPK so we know we are looking for an audio file hidden in the image. Use binwalk -e to extract the audio.wav file. Listening to the audio it sounds like morse code. Use MorseCode.World to extract the message from the audio recording. 50 43 54 46 7B 64 30 5F 79 30 55 5F 6B 4E 30 57 5F 68 30 57 5F 74 30 5F 52 33 34 44 5F 6D 30 72 35 33 5F 43 30 64 33 3F 7D Use RapidTables to decode the hex for the flag.
category: forensics
triggers: [capybara forensics, general, 2023 patriot ctf, capybara, forensics]
tools: [strings, file, binwalk]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-ba8748bc3e8c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Capybara, (forensics)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-ba8748bc3e8c.json` (`TECH-AA5457E5716E15E8`)
**Source validation:** `imported`

## When to use

- Capybara, (forensics)
- general
- 2023 Patriot CTF

## Steps

### 1. Solution

strings gives us the text audio.wavPK so we know we are looking for an audio file hidden in the image. Use binwalk -e to extract the audio.wav file. Listening to the audio it sounds like morse code. Use MorseCode.World to extract the message from the audio recording. 50 43 54 46 7B 64 30 5F 79 30 55 5F 6B 4E 30 57 5F 68 30 57 5F 74 30 5F 52 33 34 44 5F 6D 30 72 35 33 5F 43 30 64 33 3F 7D Use RapidTables to decode the hex for the flag.

**Expected:** gives us the text audio.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
