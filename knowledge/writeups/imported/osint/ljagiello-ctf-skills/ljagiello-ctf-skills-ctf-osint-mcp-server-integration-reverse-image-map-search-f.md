# CTF OSINT - MCP Server Integration - Reverse-Image & Map Search Flows

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E73BBB15088B14D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/tools-mcp.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/tools-mcp.md#reverse-image-map-search-flows
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Reverse-image search and map exploration are multi-step interactive flows the agent can script end to end.

## Concept

Apply the documented Reverse-Image & Map Search Flows technique when a challenge shows the same pattern.

## Objective

Apply the documented Reverse-Image & Map Search Flows technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Reverse-image search and map exploration are multi-step interactive flows the agent can script end to end.
- Reverse-Image & Map Search Flows

## Phases

### analysis: Recognize Reverse-Image & Map Search Flows

Reverse-image search and map exploration are multi-step interactive flows the agent can script end to end.

### exploitation: Reverse-Image & Map Search Flows

Apply the documented reverse-image & map search flows technique with challenge-specific parameters and inspect the result.

**Expected:** # Reverse image search
browser_navigate "https://images.google.com"
browser_click 
browser_type  "https://example.com/clue.jpg"
browser_press_key Enter
browser_snapshot                # read the visual-match results + candidate locations

# Map / Street View narrowing (cross-ref geolocation-and-media.md)
browser_navigate "https://www.google.com/maps/@,,3a,75y/data=..."
browser_take_screenshot         # compare panorama landmarks against the target photo

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/tools-mcp.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/tools-mcp.md#reverse-image-map-search-flows

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
