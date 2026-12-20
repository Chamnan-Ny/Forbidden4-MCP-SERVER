# DeckForge -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1F4298F3E3E19B97`
> Repository: secopssite/BHMEA26
> Original path: web/deckforge.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/web/deckforge.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** medium

## Description

DeckForge renders attacker HTML into preview images with a real browser (local resources enabled) and a nearby ChromeDriver helper. Make the render read a runner-local flag file and smuggle it out through the preview pipeline — never uploading it.

## Concept

DeckForge renders attacker HTML into preview images with a real browser (local resources enabled) and a nearby ChromeDriver helper. Make the render read a runner-local flag file and smuggle it out through the preview pipeline — never uploading it.

## Objective

Reproduce the documented solution for DeckForge -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y curl python3 && pip3 install requests

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. Collect the flag
- Official detail (from the author writeup)

## Tools

curl, python, file

## Phases

### flag_recovery: 3. Collect the flag

exploit.py in the folder automates the SSRF-to-ChromeDriver read. Gotcha: respawning the helper with --remote-debugging-pipe without disable-crashpad segfaults it — respawn the container clean instead.

```bash
# your listener receives:  /?d=...BHFlagY%7B3bc751...%7D...
```

### analysis: Official detail (from the author writeup)

Your rendered page scans the internal ports 38560-38567, creates a WebDriver session (the driver runs --allowed-origins=*), and thereby gains the higher-privileged runner context. It locates the flag filename in a local directory and returns the content encoded as grayscale brightness bars in the preview JPEG (decode the bars → bytes).

**Expected:** Entry point   : /html-to-image
Capabilities  : JavaScript + file:// enabled in the renderer
Internal svc  : ChromeDriver, candidate ports 38560..38567
Chrome option : --allowed-origins=*   (lets your page create a WebDriver session)
Exfil         : JPEG grayscale brightness bars (encode flag bytes as pixel brightness)

## Source

- Repository: `secopssite/BHMEA26`
- Path: `web/deckforge.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/web/deckforge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
