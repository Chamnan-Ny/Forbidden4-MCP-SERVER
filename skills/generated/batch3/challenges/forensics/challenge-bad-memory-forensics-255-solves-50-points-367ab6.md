---
id: challenge-bad-memory-forensics-255-solves-50-points-367ab6
name: Bad Memory (forensics, 255 solves, 50 points)
description: I know that I have to find a password and MD5 hash it for the flag. Using file it says the file is Data. Opening as txt is gibberish. I've tried grepping for password, opening in autopsy, opening in FTK, but most programs can't determine the file structure. Also tried foremost to see if it would extract the deleted files. Reinstalled Volatiltiy3 in Kali and got it working. Worked my way through the windows. to see what will give me the password. Used python3 vol.py -f /media/sf_Kali_Shared/huntress/memory/image/image.bin windows.hashdump.Hashdump and received a few hashes to check out. Cracked
category: forensics
triggers: [bad memory forensics 255 solves 50 points, memory_forensics, unknown, bad, memory, forensics, solves, points]
tools: [python, file, foremost, volatility, autopsy]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-2f63724336e8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Bad Memory (forensics, 255 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-2f63724336e8.json` (`TECH-5930C8219128F1D3`)
**Source validation:** `imported`

## When to use

- Bad Memory (forensics, 255 solves, 50 points)
- memory_forensics
- Unknown

## Steps

### 1. Solution

I know that I have to find a password and MD5 hash it for the flag. Using file it says the file is Data. Opening as txt is gibberish. I've tried grepping for password, opening in autopsy, opening in FTK, but most programs can't determine the file structure. Also tried foremost to see if it would extract the deleted files. Reinstalled Volatiltiy3 in Kali and got it working. Worked my way through the windows. to see what will give me the password. Used python3 vol.py -f /media/sf_Kali_Shared/huntr

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
