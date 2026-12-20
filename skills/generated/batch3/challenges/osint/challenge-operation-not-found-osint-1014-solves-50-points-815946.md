---
id: challenge-operation-not-found-osint-1014-solves-50-points-815946
name: Operation Not Found (OSINT, 1014 solves, 50 points)
description: The link takes you to a street view of a building that you have to pinpoint. You can see construction is being done to the building. I can't see much else in the street scene that looks like it could be a clue. I googled the construction company and they have locations in almost 10 cities. I notice the streetview picture has Google 2019 on it so we are looking for a building that was worked on in 2019. The comapny website has press releases for their projects so I looked at the 2019 blogs. https://www.brasfieldgorrie.com/2019/. Nothing really looks like the building but I'm checking the addres
category: osint
triggers: [operation not found osint 1014 solves 50 points, general, 2023 huntress ct, operation, not, found, osint, solves, points]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-a7dfa0b9dd56
source_type: challenge
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Operation Not Found (OSINT, 1014 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-a7dfa0b9dd56.json` (`TECH-C59C90D60C97E862`)
**Source validation:** `imported`

## When to use

- Operation Not Found (OSINT, 1014 solves, 50 points)
- general
- 2023 Huntress Ct

## Steps

### 1. Solution

The link takes you to a street view of a building that you have to pinpoint. You can see construction is being done to the building. I can't see much else in the street scene that looks like it could be a clue. I googled the construction company and they have locations in almost 10 cities. I notice the streetview picture has Google 2019 on it so we are looking for a building that was worked on in 2019. The comapny website has press releases for their projects so I looked at the 2019 blogs. https

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
