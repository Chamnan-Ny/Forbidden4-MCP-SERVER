# Social Media OSINT - Twitter/X Account Tracking

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D397F796EC810DF9`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/social-media.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/social-media.md#twitterx-account-tracking
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Persistent numeric User ID (key technique): Every Twitter/X account has a permanent numeric ID that never changes Access any account by ID: https://x.com/i/user/ -- works even after username changes Find user ID from archived pages (JSON-LD "author":{"identifier":"..."}) Useful when username is deleted/changed but you have the ID from forensic artifacts

## Concept

Apply the documented Twitter/X Account Tracking technique when a challenge shows the same pattern.

## Objective

Apply the documented Twitter/X Account Tracking technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Persistent numeric User ID (key technique): Every Twitter/X account has a permanent numeric ID that never changes Access any account by ID: https://x.com/i/user/ -- works even afte
- Twitter/X Account Tracking

## Tools

curl

## Phases

### analysis: Recognize Twitter/X Account Tracking

Persistent numeric User ID (key technique): Every Twitter/X account has a permanent numeric ID that never changes Access any account by ID: https://x.com/i/user/ -- works even after username changes Find user ID from archived pages (JSON-LD "author":{"identifier":"..."}) Useful when username is deleted/changed but you have the ID from forensic artifacts

### exploitation: Twitter/X Account Tracking

Apply the documented twitter/x account tracking technique with challenge-specific parameters and inspect the result.

```bash
# Find all archived URLs for a username
curl "http://web.archive.org/cdx/search/cdx?url=twitter.com/USERNAME*&output=json&fl=timestamp,original,statuscode"

# Also check profile images
curl "http://web.archive.org/cdx/search/cdx?url=pbs.twimg.com/profile_images/*&output=json"

# Check t.co shortlinks
curl "http://web.archive.org/cdx/search/cdx?url=t.co/SHORTCODE&output=json"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/social-media.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/social-media.md#twitterx-account-tracking

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
