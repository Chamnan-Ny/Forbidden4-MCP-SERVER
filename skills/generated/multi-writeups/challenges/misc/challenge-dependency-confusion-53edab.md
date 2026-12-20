---
id: challenge-dependency-confusion-53edab
name: Dependency Confusion
description: In summary, a dependency confusion vulnerability occurs when a project is using a library with a misspelled name, inexistent or with an unspecified version and the used dependency repository allows to gather updated versions from public repositories. Misspelled: Import reqests instead of requests Inexistent: Import company-logging, an internal library which no longer exists Unspecified version: Import an internal existent company-requests library , but the repo check public repos to see if there are greater versions.
category: misc
triggers: [dependency confusion, general, unknown, dependency, confusion]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-fd92b71a0415
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Dependency Confusion

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-fd92b71a0415.json` (`TECH-BC761C674AC50D20`)
**Source validation:** `imported`

## When to use

- Dependency Confusion
- general
- Unknown

## Steps

### 1. Exploitation

{% hint style="warning" %} In all cases the attacker just need to publish a malicious package with name of libraries used by the victim company. {% endhint %}

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
