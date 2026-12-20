# Dead Drop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73BFBDA60BB0B2CB`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: web/Dead Drop/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Dead%20Drop/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This web challenge exploits a parser mismatch between a CSS validator and HTML to exfiltrate a private pickup log.

## Concept

The original analysis establishes the report bot's private-page visit and the stored CSS validation. The existing attribute discovery and prefix recovery were consolidated into one run.

## Objective

Reproduce the documented solution for Dead Drop and recover the flag.

## Prerequisites

- The original analysis establishes the report bot's private-page visit and the stored CSS validation. The existing attribute discovery and prefix recovery were consolidated into one run.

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

A string that appears to be a CSS comment is interpreted as an HTML raw-text closing tag, injecting a new style block. Attribute selectors and external background requests recover the flag-bearing attribute and then its value prefix by prefix.

**Expected:** Breakout: /*ATTACKER_CSS*/
Target: private pickup log
Discovery: CSS attribute selectors
Exfiltration: external background requests
Recovery: prefix oracle over the value attribute

### exploitation: Solution and Reproduction

../solve.py reads the HTTP endpoint from ../instance.json and automates collector creation, bot reporting, attribute discovery, and value recovery. Progress is stored under output/.

```bash
python solve.py
```

**Expected:** output/.

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- A string accepted by a filter is not guaranteed to retain the same meaning in the final HTML context.
- Both validator and browser parsing boundaries must be analyzed.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `web/Dead Drop/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Dead%20Drop/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
