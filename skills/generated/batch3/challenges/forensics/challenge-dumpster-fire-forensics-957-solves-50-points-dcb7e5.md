---
id: challenge-dumpster-fire-forensics-957-solves-50-points-dcb7e5
name: Dumpster Fire (forensics, 957 solves, 50 points)
description: The provided zip file contains an entire linux file system. Since we are looking for passwords I checked out etc/shadow and ect/passwd. Normally shadow contains hashed passwords but this one has all of the hashes deleted. The description mentions foxes so looked in the firefox folder and grepped passw. It gave me encryptedPassword":"MFIEEPgAAAAAAAAAAAAAAAAAAAEwFAYIKoZIhvcNAwcECEcjS+e6bXjFBCgCQ0p/1wCqPUmdgXdZWlohMXan4C3jD0bQgzsweyVEpAjJa+P9eOU4" which I can't seem to decrypt. Using Firefox Decrypt we get the flag.
category: forensics
triggers: [dumpster fire forensics 957 solves 50 points, general, unknown, dumpster, fire, forensics, solves, points]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-51612799296c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Dumpster Fire (forensics, 957 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-51612799296c.json` (`TECH-5A27EA1155BEC1E1`)
**Source validation:** `imported`

## When to use

- Dumpster Fire (forensics, 957 solves, 50 points)
- general
- Unknown

## Steps

### 1. Solution

The provided zip file contains an entire linux file system. Since we are looking for passwords I checked out etc/shadow and ect/passwd. Normally shadow contains hashed passwords but this one has all of the hashes deleted. The description mentions foxes so looked in the firefox folder and grepped passw. It gave me encryptedPassword":"MFIEEPgAAAAAAAAAAAAAAAAAAAEwFAYIKoZIhvcNAwcECEcjS+e6bXjFBCgCQ0p/1wCqPUmdgXdZWlohMXan4C3jD0bQgzsweyVEpAjJa+P9eOU4" which I can't seem to decrypt. Using Firefox Decryp

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
