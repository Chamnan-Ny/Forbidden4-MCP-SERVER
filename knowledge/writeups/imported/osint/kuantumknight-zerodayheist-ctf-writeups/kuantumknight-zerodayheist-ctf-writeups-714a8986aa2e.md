# 12 — The Review Heist

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5387A061BDF13A6F`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 12-review-heist.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/12-review-heist.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `social_media_osint`
**Platform:** What to Check
**Difficulty:** medium

## Description

"The best place to hide a secret is where nobody thinks to look." During reconnaissance, Berlin discovered that CyberHX had once responded to a seemingly harmless public review. The challenge suggested that a hidden message was concealed within that conversation. A pure OSINT challenge — no files, no tools, just internet research and attention to detail. The flag is hidden inside a Google Review response made by the CTF organiser.

## Concept

"The best place to hide a secret is where nobody thinks to look." During reconnaissance, Berlin discovered that CyberHX had once responded to a seemingly harmless public review. The challenge suggested that a hidden message was concealed within that conversation. A pure OSINT challenge — no files, no tools, just internet research and attention to detail. The flag is hidden inside a Google Review response made by the CTF organiser.

## Objective

Reproduce the documented solution for 12 — The Review Heist and recover the flag.

## Prerequisites

- Google Search Google Maps / Google Business Browser (no special tools needed)

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Find CyberHX on Google
- Step 4 — Extract the Flag
- OSINT Methodology for Review-Based Challenges

## Tools

strings

## Phases

### analysis: Step 2 — Find CyberHX on Google

Navigate to the Google Business Profile for CyberHX: Search "CyberHX" on Google Maps / Google Search Click "Reviews" on the business panel

**Expected:** Search: CyberHX site:google.com OR "CyberHX" reviews
Search: CyberHX CTF cybersecurity

### flag_recovery: Step 4 — Extract the Flag

Extracting the concealed text from the review response revealed:

Documented artifact:
<REDACTED_FLAG>

### analysis: OSINT Methodology for Review-Based Challenges

When a challenge points to "public reviews" or "business responses":

Documented artifact:
1. Identify the business name (given directly or via clue)
2. Search Google Maps / Google Search for the business
3. Open the Google Business Profile
4. Click → Reviews
5. Look at both customer reviews AND business responses
6. Check all review platforms: Google, Yelp, Trustpilot, G2, Glassdoor
7. Read every character — flags can be embedded anywhere

## Lessons Learned

- "Hidden in plain sight" is the most elegant CTF technique — the flag was publicly accessible the entire time, just in a place no one thinks to look.
- Business review responses are underexplored OSINT surfaces — most people only read the review, not the response.
- OSINT challenges reward lateral thinking — keywords in descriptions are not vague, they're precise.
- "Responded to a review" has one meaning.
- No tools needed — the most satisfying CTF wins sometimes require only a browser and careful reading.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `12-review-heist.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/12-review-heist.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
