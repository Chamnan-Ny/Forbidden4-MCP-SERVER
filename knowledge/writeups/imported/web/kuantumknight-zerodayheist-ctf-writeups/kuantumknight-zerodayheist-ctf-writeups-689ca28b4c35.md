# 11 — Shadow of the Panther

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4BEE206FD683C1D2`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 11-shadow-of-the-panther.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/11-shadow-of-the-panther.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

The courier "Amara N'Kalo" vanished while transporting star-metal from the kingdom of Nyota. Four images were found at the scene. Follow the trail. A multi-stage OSINT challenge built around a fictional courier who left clues across image metadata and a GitHub repository. Three flag fragments are hidden across different locations — README, deleted git history, and a disallowed robots.txt path.

## Concept

The courier "Amara N'Kalo" vanished while transporting star-metal from the kingdom of Nyota. Four images were found at the scene. Follow the trail. A multi-stage OSINT challenge built around a fictional courier who left clues across image metadata and a GitHub repository. Three flag fragments are hidden across different locations — README, deleted git history, and a disallowed robots.txt path.

## Objective

Reproduce the documented solution for 11 — Shadow of the Panther and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Tools

file, exiftool, git

## Phases

### exfiltration: Step 1 — Extract EXIF Metadata from All 4 Images

The first move in any OSINT image challenge: Results: Each image provides a different clue. Together, they form a complete roadmap.

```bash
exiftool *.jpg
```

### lateral_movement: Step 2 — Pivot to GitHub

The most direct clue: "The courier trusted code more than memory: amara-nkalo" Username amara-nkalo → search GitHub: Found: one public repository named royal-ledger (description: "Courier records from Talona archives").

**Expected:** https://github.com/amara-nkalo

### analysis: Fragment 1 — README.md (Plaintext)

Navigate to: The README contains a plaintext line: Fragment 1: <REDACTED_FLAG>

Documented artifact:
The first fragment: <REDACTED_FLAG>

**Expected:** https://github.com/amara-nkalo/royal-ledger/blob/main/README.md

### analysis: Fragment 2 — Deleted File in Git History

Clue from royal_mask_archive.jpg: "Check the deleted patrol route." "History remembers what was removed." → Git history contains deleted files that are still recoverable. Recover the file from the creation commit: Fragment 2: trails_

```bash
# Clone the repo
git clone https://github.com/amara-nkalo/royal-ledger
cd royal-ledger

# View all commits
git log --all --oneline

# Output:
# 5f12ba75 Delete patrol-route.txt
# edebd459 Update patrol-route.txt
# 4f02b35c Create patrol-route.txt   ← recover from here
```

### analysis: Fragment 2 — Deleted File in Git History (command 2)

Clue from royal_mask_archive.jpg: "Check the deleted patrol route." "History remembers what was removed." → Git history contains deleted files that are still recoverable. Recover the file from the creation commit: Fragment 2: trails_

```bash
git show 4f02b35c:patrol-route.txt

# Output:
# Talona East Gate
# Archive Tower
# Second fragment: trails_
```

### analysis: Fragment 3 — robots.txt → Disallowed Path

Clues from talona_city_skyline.jpg: "Look where robots are warned." → robots.txt "Crawlers were told not to enter the silent path." → a Disallow entry Also from star_metal_shard.jpg: "TXT remembers what HTML hides." → the .txt file holds the path, not the HTML page "The final whisper is not on the page, but around the domain." → GitHub Pages The repo has a GitHub Pages site. Check its robots.txt: Contents: Visit the disallowed path: Page content: Third Fragment: never_fade} Fragment 3: never_fad

**Expected:** https://amara-nkalo.github.io/royal-ledger/robots.txt
...
User-agent: *
Disallow: /silent-claw
...
https://amara-nkalo.github.io/royal-ledger/silent-claw
# or
https://amara-nkalo.github.io/royal-ledger/silent-claw.html

## Lessons Learned

- EXIF metadata is a pivot point, not just a destination — each image's metadata pointed to the next step, not the final answer.
- Git history is permanent — deleting a file in git doesn't remove it from history.
- git log --all and git show recover anything that was ever committed.
- robots.txt Disallow entries are OSINT goldmines — they tell you exactly where the interesting content is.
- Fragment-based flags require patience — you must find all pieces before the flag makes sense.
- Don't submit partial fragments.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `11-shadow-of-the-panther.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/11-shadow-of-the-panther.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
