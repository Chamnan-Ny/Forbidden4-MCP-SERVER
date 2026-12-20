---
id: challenge-lyra-4ac1d6
name: Lyra
description: How can we find her? Well using the previous list again: So we are looking for a Lyra Patte. Orion was on twitter, maybe I can find her there as well? Great! Now what does she have here? Is there maybe some sort of vulnerability or disclosure on their site? Time to check it out! https://constellations.page/constellations-documents/1/ At first glance this is an extremely boring document. All we have are Hiring Guidelines. But wait! Is that really all? Take a look at the URL: It works! Now just to find the page with a flag (fuzzing can be used, but this is easily done just manually. Check if the
category: misc
triggers: [lyra, general, unknown]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-nahamcon-2021-writeups-18201c81a42f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Lyra

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-nahamcon-2021-writeups-18201c81a42f.json` (`TECH-801CC662646DBA96`)
**Source validation:** `imported`

## When to use

- Lyra
- general
- Unknown

## Steps

### 1. Finding Lyra

How can we find her? Well using the previous list again: So we are looking for a Lyra Patte. Orion was on twitter, maybe I can find her there as well? Great! Now what does she have here? Is there maybe some sort of vulnerability or disclosure on their site? Time to check it out! https://constellations.page/constellations-documents/1/ At first glance this is an extremely boring document. All we have are Hiring Guidelines. But wait! Is that really all? Take a look at the URL: It works! Now just to Documented artifact: https://constellations.page/constellations-documents/1/ constellations-documents => Folder /1/ => 1st file

### 2. Finding Lyra (command 2)

How can we find her? Well using the previous list again: So we are looking for a Lyra Patte. Orion was on twitter, maybe I can find her there as well? Great! Now what does she have here? Is there maybe some sort of vulnerability or disclosure on their site? Time to check it out! https://constellations.page/constellations-documents/1/ At first glance this is an extremely boring document. All we have are Hiring Guidelines. But wait! Is that really all? Take a look at the URL: It works! Now just to Documented artifact: https://constellations.page/constellations-documents/5/ CONSTELLATIONS Default Account Passwords INTERNAL: this should not be shared outside of the org Personnel Names User accounts following the naming convention of lowercase firstname. orion pavo gus vela hercules leo lyra gemini Default Passwords <REDACTED_FLAG> starstar allstars starstruck starshine starsky popstars starship ....

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
