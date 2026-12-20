---
id: challenge-cache-me-outside-8dd8c9
name: Cache Me Outside
description: "Can you find this ex hacker turned outdoorsman?"* A beginner-friendly OSINT room built around a fictional retired hacker who left digital breadcrumbs across fitness apps, GitHub, email, and social media. You start with a single conversation screenshot and reconstruct his identity step by step. Objectives: Identify the target's full name Recover an accidentally exposed email address Obtain a phone number through email interaction Geolocate the city from a social media photo Pinpoint a specific tram station from post context
category: osint
triggers: [cache me outside, username_investigation, tryhackme, cache, outside]
tools: [git, sherlock, holehe]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: elyasuuuuu-write-up-009954d7e933
source_type: challenge
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Cache Me Outside

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `elyasuuuuu-write-up-009954d7e933.json` (`TECH-AF68BF54C5886282`)
**Source validation:** `imported`

## When to use

- Cache Me Outside
- username_investigation
- TryHackMe

## Steps

### 1. Step 2 — Exposed Email (Git Commit Metadata)

Follow the GitHub link from Komoot: The profile page does not show an email, but Git stores author metadata inside commits.

**Expected:** https://github.com/jiml33t/jiml33t

### 2. Method B — View the commit patch directly

The patch header contains the author email in the From: field — accidentally committed and never scrubbed. Submit the email as Question 2. Documented artifact: https://github.com/jiml33t/jiml33t/commit/.patch

### 3. Investigation process

1. Open Google Maps around the irigatii.ro location in the identified city 2. Find nearby tram lines and terminus stations 3. Cross-reference with the Auchan supermarket proximity 4. Read the post text carefully for station name hints A targeted search helps narrow it down: Submit the exact tram station name as Question 5.

**Expected:** tram station near IRIGATII.RO billboard Calea Buziașului Timișoara Romania

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
