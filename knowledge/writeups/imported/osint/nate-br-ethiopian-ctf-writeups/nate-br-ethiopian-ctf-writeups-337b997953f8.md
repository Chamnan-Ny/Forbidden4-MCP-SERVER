# The Missing Friend — Coffee Shop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12CEC04213BFE679`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/osint/The Missing Friend — Coffee Shop.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/osint/The%20Missing%20Friend%20—%20Coffee%20Shop.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `domain_investigation`
**Platform:** BunaByte
**Difficulty:** 

## Description

A photo-based OSINT challenge: a missing friend left behind a picture of the coffee shop where they were last seen, plus a cryptic clue about their whereabouts. The task is to identify the establishment. Files: coffee.zip → image.jpg Knowns: Location: Addis Ababa, Ethiopia Clue: *"I'm chilling where the coffee is strong and the view is green."* Flag format: <REDACTED_FLAG> (example: [REDACTED])

## Concept

A photo-based OSINT challenge: a missing friend left behind a picture of the coffee shop where they were last seen, plus a cryptic clue about their whereabouts. The task is to identify the establishment. Files: coffee.zip → image.jpg Knowns: Location: Addis Ababa, Ethiopia Clue: *"I'm chilling where the coffee is strong and the view is green."* Flag format: <REDACTED_FLAG> (example: [REDACTED])

## Objective

Reproduce the documented solution for The Missing Friend — Coffee Shop and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extract and Analyze the Challenge

## Tools

file

## Phases

### exfiltration: 1. Extract and Analyze the Challenge

The challenge provides: A photo of a coffee shop exterior Location: Addis Ababa, Ethiopia Clue: "I'm chilling where the coffee is strong and the view is green." Flag format: <REDACTED_FLAG> (example: [REDACTED])

```bash
unzip coffee.zip
Files: image.jpg

file image.jpg
image.jpg: JPEG image, 900x500 pixels
```

## Lessons Learned

- Photo analysis — identify key visual elements (building style, signage, plants, location markers) before searching; every detail narrows the candidate set.
- Geographic profiling — the stated location (Addis Ababa) bounds the search space; combine it with the clue to rank candidates.
- Clue interpretation — break "the coffee is strong and the view is green" into actionable search terms rather than searching the sentence verbatim.
- Brand recognition — knowing that Tomoca is Ethiopia's most iconic coffee brand makes "strong coffee" click; domain knowledge about the region is a force multiplier in OSINT.
- Visual matching — confirm the answer by matching the photo against the candidate's known aesthetics (glass, marble, greenery) instead of stopping at the first plausible name.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/osint/The Missing Friend — Coffee Shop.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/osint/The%20Missing%20Friend%20—%20Coffee%20Shop.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
