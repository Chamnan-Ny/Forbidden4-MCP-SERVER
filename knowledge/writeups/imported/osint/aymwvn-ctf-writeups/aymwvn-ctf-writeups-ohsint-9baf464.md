# OhSINT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-101692BB65BC45F7`
> Repository: Aymwvn/CTF-Writeups
> Original path: osint/thm_ohsint/README.md
> Source: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/osint/thm_ohsint/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** TryHackMe
**Difficulty:** easy

## Description

You're handed a single starting artifact — a profile picture (WindowsXP.jpg) — and nothing else. The entire room is a pivot chain: every answer you find becomes the input for the next question. No exploitation, no terminal — just methodically working outward from one image to a full digital footprint (username, real name, city, email, home network, holiday location, and a hidden password).

## Concept

You're handed a single starting artifact — a profile picture (WindowsXP.jpg) — and nothing else. The entire room is a pivot chain: every answer you find becomes the input for the next question. No exploitation, no terminal — just methodically working outward from one image to a full digital footprint (username, real name, city, email, home network, holiday location, and a hidden password).

## Objective

You're handed a single starting artifact — a profile picture (WindowsXP.jpg) — and nothing else. The entire room is a pivot chain: every answer you find becomes the input for the next question. No exploitation, no terminal — just methodically working outward from one image to a full digital footprint (username, real name, city, email, home network, holiday location, and a hidden password).

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- OSINT Methodology EXIF/Metadata Analysis Google Dorking WiGLE.net / Wardriving Data HTML Source Inspection Cross-Platform Identity Correlation Digital Footprint Analysis

## Tools

file, exiftool

## Phases

### analysis: 2. EXIF Metadata → GPS Coordinates and Username

Running exiftool against the starting image dumps every metadata field baked into the file: Two fields matter immediately: GPS Latitude / GPS Longitude: 54°17'41.27" N, 2°15'1.33" W — a precise real-world coordinate pair, embedded automatically by whatever device captured the original photo. Copyright: OWoodflint — the photographer tagged their own username directly in the file's metadata. That single field is the pivot for the entire rest of the room: OWoodflint becomes the identity to search e

```bash
exiftool WindowsXP_1551719014755.jpg
```

### analysis: 5. Google Dorking to Clean Up the Search

At this point the target's username was common enough that a plain search buried real leads under other people's TryHackMe writeups. Running: filters those out and surfaces the actual source pages: a personal site (owoodflint.com), the GitHub people_finder repo, the X profile, and the WordPress blog — all in one clean result set. Why this matters as a habit: once your target has any public footprint tied to a CTF room (or a real investigation with noisy search results), a two-second -exclude sav

**Expected:** OWoodflint -tryhackme -writeup

### exploitation: 10. View-Source — Confirming the Hidden Password

To confirm it directly at the source rather than trust a search snippet, pulling up view-source: on the blog post shows the actual HTML: White text (color:#ffffff) on a white page background — invisible to a normal reader, but sitting in plain text in the DOM. This answers *"What is the person's password?" → pennYDr0pper.!*

Documented artifact:
pennYDr0pper.!

**Expected:** shows the actual HTML: White text (color:#ffffff) on a white page background — invisible to a normal reader, but sitting in plain text in the DOM.

## Lessons Learned

- This room is less about any single "trick" and more about discipline in pivoting: every finding is only useful if you immediately ask "what does this let me search next?" A JPEG's EXIF metadata leaked both a GPS location and a self-tagged username, that username led to a blog and a repo, the repo le
- Three techniques worth internalizing for future OSINT work or recon phases of a pentest: 1.
- Before reverse image search, before manual digging — pull the EXIF/XMP headers with exiftool.
- It's the cheapest possible move and, as this room proves, it can hand you the entire pivot chain's starting point in one command (here, a Copyright field that was literally the target's username).

## Source

- Repository: `Aymwvn/CTF-Writeups`
- Path: `osint/thm_ohsint/README.md`
- Commit: `ab5c7caad986ebdfcc99c1677aea89f82f12d053`
- URL: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/osint/thm_ohsint/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
