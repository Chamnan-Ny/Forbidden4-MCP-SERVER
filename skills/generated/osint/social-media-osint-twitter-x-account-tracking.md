---
id: social-media-osint-twitter-x-account-tracking
name: Social Media OSINT - Twitter/X Account Tracking
description: Persistent numeric User ID (key technique): Every Twitter/X account has a permanent numeric ID that never changes Access any account by ID: https://x.com/i/user/ -- works even after username changes Find user ID from archived pages (JSON-LD "author":{"identifier":"..."}) Useful when username is deleted/changed but you have the ID from forensic artifacts
category: osint
triggers: [twitter x account tracking, username_investigation, osint, social, media, twitter, account, tracking]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: ljagiello-ctf-skills-social-media-osint-twitter-x-account-tracking-d908697
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Social Media OSINT - Twitter/X Account Tracking

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-social-media-osint-twitter-x-account-tracking-d908697.json` (`TECH-D397F796EC810DF9`)
**Source validation:** `imported`

## When to use

- Twitter/X Account Tracking
- username_investigation
- osint

## Steps

### 1. Recognize Twitter/X Account Tracking

Persistent numeric User ID (key technique): Every Twitter/X account has a permanent numeric ID that never changes Access any account by ID: https://x.com/i/user/ -- works even after username changes Find user ID from archived pages (JSON-LD "author":{"identifier":"..."}) Useful when username is deleted/changed but you have the ID from forensic artifacts

### 2. Twitter/X Account Tracking

Apply the documented twitter/x account tracking technique with challenge-specific parameters and inspect the result.

```bash
# Find all archived URLs for a username
curl "http://web.archive.org/cdx/search/cdx?url=twitter.com/USERNAME*&output=json&fl=timestamp,original,statuscode"

# Also check profile images
curl "http://web.archive.org/cdx/search/cdx?url=pbs.twimg.com/profile_images/*&output=json"

# Check t.co shortlinks
curl "http://web.archive.org/cdx/search/cdx?url=t.co/SHORTCODE&output=json"
```

## Placeholders to review

`USERNAME`, `SHORTCODE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
