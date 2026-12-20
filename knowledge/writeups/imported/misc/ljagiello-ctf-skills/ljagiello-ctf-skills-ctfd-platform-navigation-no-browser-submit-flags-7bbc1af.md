# CTFd Platform Navigation (No Browser) - Submit Flags

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D5F9BE7E4295D1B8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/ctfd-navigation.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/ctfd-navigation.md#submit-flags
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Response statuses:

## Concept

Apply the documented Submit Flags technique when a challenge shows the same pattern.

## Objective

Apply the documented Submit Flags technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Response statuses:
- Submit Flags

## Tools

curl

## Phases

### analysis: Recognize Submit Flags

Response statuses:

### exploitation: Submit Flags

Apply the documented submit flags technique with challenge-specific parameters and inspect the result.

```bash
# Submit a flag
curl -s -X POST -H "Authorization: Token $CTF_TOKEN" \
  -H "Content-Type: application/json" \
  "$CTF_URL/api/v1/challenges/attempt" \
  -d "{\"challenge_id\": $CHALL_ID, \"submission\": \"\"}" | jq .
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/ctfd-navigation.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/ctfd-navigation.md#submit-flags

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
