---
id: challenge-wimble-forensics-808-solves-50-points-2bec9d
name: Wimble (forensics, 808 solves, 50 points)
description: Using file on the downloaded file gives us: fetch: Windows imaging (WIM) image v1.13, XPRESS compressed, reparse point fixup Windows Imaging Format (WIM) is used for the creation and distribution of disk image files. Tried a tool to read the .pf files WinPrefetchView. Windows Prefetch did not give me the ability to search within all of the files and directories. I installed PECmd.exe and .NET 6 to give that a try. Ran PECmd in the windows CLI and output the results to a txt file. Open the resulting text file and search for "<REDACTED_FLAG>" will give you the flag.
category: forensics
triggers: [wimble forensics 808 solves 50 points, disk_forensics, unknown, wimble, forensics, solves, points]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-6204dd20a72a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Wimble (forensics, 808 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-6204dd20a72a.json` (`TECH-AAE09452E455B99D`)
**Source validation:** `imported`

## When to use

- Wimble (forensics, 808 solves, 50 points)
- disk_forensics
- Unknown

## Steps

### 1. Solution

Using file on the downloaded file gives us: fetch: Windows imaging (WIM) image v1.13, XPRESS compressed, reparse point fixup Windows Imaging Format (WIM) is used for the creation and distribution of disk image files. Tried a tool to read the .pf files WinPrefetchView. Windows Prefetch did not give me the ability to search within all of the files and directories. I installed PECmd.exe and .NET 6 to give that a try. Ran PECmd in the windows CLI and output the results to a txt file. Open the result

**Expected:** gives us: fetch: Windows imaging (WIM) image v1.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
