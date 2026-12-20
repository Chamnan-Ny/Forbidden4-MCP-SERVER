# 13 — What Hashtag? (IxEdge Forge)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48D0F36F7A88FC89`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 13-ixedge-forge-hashtag.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/13-ixedge-forge-hashtag.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** easy

## Description

Every company loves their identity, so thus our Organizers 💀💀📛📛 What hashtag is mentioned in every post of IxEdge Forge's Social Media Channels? A social media OSINT challenge — identify a recurring hashtag used consistently across all posts of the company IxEdge Forge.

## Concept

Every company loves their identity, so thus our Organizers 💀💀📛📛 What hashtag is mentioned in every post of IxEdge Forge's Social Media Channels? A social media OSINT challenge — identify a recurring hashtag used consistently across all posts of the company IxEdge Forge.

## Objective

Reproduce the documented solution for 13 — What Hashtag? (IxEdge Forge) and recover the flag.

## Prerequisites

- Google Search Instagram (web browser) Browser (no special tools needed)

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Every professional brand uses a consistent hashtag strategy:
- Brand hashtag (#ixedgeforge) — always included, makes all their content searchable
- Campaign hashtags — temporary, tied to a specific promotion
- Community hashtags — industry-wide tags for discoverability
- The challenge exploits this predictable behaviour — if a company uses a hashtag in *every* post, it's almost certainly their own brand name.

## Phases

### analysis: Step 2 — Platform Search

Search for "IxEdge Forge" across major social media platforms: Finding: IxEdge Forge maintains an active Instagram account.

Documented artifact:
Platforms to check (priority order for CTF OSINT):
1. Instagram   — visual brand-heavy, hashtag-rich
2. Twitter/X   — frequent posting, hashtag culture
3. LinkedIn    — professional presence
4. Facebook    — business pages
5. YouTube     — video descriptions

### analysis: Step 4 — Verify Across Posts

Cross-check at least 3–5 posts to confirm the hashtag appears in all of them. Consistency = confidence.

Documented artifact:
Post 1: ... #ixedgeforge ✓
Post 2: ... #ixedgeforge ✓
Post 3: ... #ixedgeforge ✓
Post 4: ... #ixedgeforge ✓

### analysis: Social Media OSINT Methodology

For any challenge involving social media brand investigation:

Documented artifact:
1. Search the brand name on every major platform
2. Identify active accounts (look for profile photos, follower counts, recent posts)
3. Check account bio / about section first (sanity check)
4. Scroll through posts looking for patterns:
   - Repeated hashtags
   - Repeated phrases / taglines
   - Pinned posts with special content
5. Check post metadata if accessible
6. Check comments and replies

## Lessons Learned

- Company brand hashtags = brand name — this is almost always true.
- If a company uses a hashtag in every post, it's #companyname.
- Instagram is the most hashtag-dense platform — for challenges involving hashtags, check Instagram first.
- OSINT challenges often have simple answers — 143 points doesn't mean complex.
- It means the target is slightly obscure to find.
- "Mentioned in every post" is the key phrase — filter for consistency, not just presence.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `13-ixedge-forge-hashtag.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/13-ixedge-forge-hashtag.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
