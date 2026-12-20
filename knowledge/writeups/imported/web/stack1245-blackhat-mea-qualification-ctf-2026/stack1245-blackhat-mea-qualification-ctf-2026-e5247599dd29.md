# DeckForge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F791A6DB3849D0FA`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: web/DeckForge/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/DeckForge/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This web challenge links JavaScript execution in an HTML-to-image feature with an internal ChromeDriver to read a local file.

## Concept

The original experiments show that the renderer permits JavaScript plus file URLs and that internal runners expose several ChromeDriver ports. Output handling was narrowed to evidence required by the final path.

## Objective

Reproduce the documented solution for DeckForge and recover the flag.

## Prerequisites

- The original experiments show that the renderer permits JavaScript plus file URLs and that internal runners expose several ChromeDriver ports. Output handling was narrowed to evidence required by the final path.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Core Analysis
- Solution and Reproduction
- Result

## Tools

python, file

## Phases

### analysis: Core Analysis

Code in the renderer scans internal ports, creates a WebDriver session, and gains the higher-privileged runner context. It locates the flag filename in a local directory and returns a JPEG encoding the content as brightness bars.

**Expected:** Entry point: /html-to-image
Browser capabilities: JavaScript + file://
Internal service: ChromeDriver
Candidate ports: 38560..38567
Chrome option: --allowed-origins=*
Exfiltration: JPEG grayscale bars

### exploitation: Solution and Reproduction

../solve.py uses the HTTP endpoint from ../instance.json to identify a helper port, create a session, locate the file, and decode the image. Evidence is stored under output/.

```bash
python solve.py
```

**Expected:** output/.

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- The boundary between the low-privileged renderer and higher-privileged automation runner is the attack surface.
- Even image-only output can carry arbitrary data through quantitative pixel values.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `web/DeckForge/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/DeckForge/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
