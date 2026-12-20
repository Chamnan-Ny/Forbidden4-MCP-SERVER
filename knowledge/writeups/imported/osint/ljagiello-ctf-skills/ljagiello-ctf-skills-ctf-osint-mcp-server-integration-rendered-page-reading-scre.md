# CTF OSINT - MCP Server Integration - Rendered-Page Reading & Screenshots

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A5BE67AC00900280`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/tools-mcp.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/tools-mcp.md#rendered-page-reading-screenshots
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Modern OSINT targets render content with JavaScript — a raw fetch returns an empty shell. Playwright reads the page *after* JS runs.

## Concept

Apply the documented Rendered-Page Reading & Screenshots technique when a challenge shows the same pattern.

## Objective

Apply the documented Rendered-Page Reading & Screenshots technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Modern OSINT targets render content with JavaScript — a raw fetch returns an empty shell. Playwright reads the page *after* JS runs.
- Rendered-Page Reading & Screenshots

## Tools

curl

## Phases

### analysis: Recognize Rendered-Page Reading & Screenshots

Modern OSINT targets render content with JavaScript — a raw fetch returns an empty shell. Playwright reads the page *after* JS runs.

### exploitation: Rendered-Page Reading & Screenshots

Apply the documented rendered-page reading & screenshots technique with challenge-specific parameters and inspect the result.

**Expected:** browser_navigate "https://example.com/profile/target"
browser_snapshot                # rendered text/links/roles as an accessibility tree
browser_take_screenshot         # capture the visual for geolocation clues
browser_evaluate "() => document.body.innerText"   # full rendered text dump

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/tools-mcp.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/tools-mcp.md#rendered-page-reading-screenshots

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
