# Cache Me Outside

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF68BF54C5886282`
> Repository: Elyasuuuuu/write-up
> Original path: TryHackMe/Cache Me Outside.md
> Source: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/Cache%20Me%20Outside.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** TryHackMe
**Difficulty:** 

## Description

"Can you find this ex hacker turned outdoorsman?"* A beginner-friendly OSINT room built around a fictional retired hacker who left digital breadcrumbs across fitness apps, GitHub, email, and social media. You start with a single conversation screenshot and reconstruct his identity step by step. Objectives: Identify the target's full name Recover an accidentally exposed email address Obtain a phone number through email interaction Geolocate the city from a social media photo Pinpoint a specific tram station from post context

## Concept

A recent post contains a photo with a visible business sign: irigatii.ro (an irrigation company).

## Objective

Reproduce the documented solution for Cache Me Outside and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Exposed Email (Git Commit Metadata)
- Method B — View the commit patch directly
- Investigation process

## Tools

git, sherlock, holehe

## Phases

### analysis: Step 2 — Exposed Email (Git Commit Metadata)

Follow the GitHub link from Komoot: The profile page does not show an email, but Git stores author metadata inside commits.

**Expected:** https://github.com/jiml33t/jiml33t

### analysis: Method B — View the commit patch directly

The patch header contains the author email in the From: field — accidentally committed and never scrubbed. Submit the email as Question 2.

Documented artifact:
https://github.com/jiml33t/jiml33t/commit/.patch

### analysis: Investigation process

1. Open Google Maps around the irigatii.ro location in the identified city 2. Find nearby tram lines and terminus stations 3. Cross-reference with the Auchan supermarket proximity 4. Read the post text carefully for station name hints A targeted search helps narrow it down: Submit the exact tram station name as Question 5.

**Expected:** tram station near IRIGATII.RO billboard Calea Buziașului Timișoara Romania

## Failed Approaches / Negative Results

- Standard username searches (Sherlock, Holehe, etc.) on jiml33t do not surface a phone number. This step requires active OSINT.

## Lessons Learned

- Always document your sources and stay within ethical OSINT boundaries — only use publicly available information.

## Source

- Repository: `Elyasuuuuu/write-up`
- Path: `TryHackMe/Cache Me Outside.md`
- Commit: `601933df3314a85d7fd873102befe0d8d300a458`
- URL: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/Cache%20Me%20Outside.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
