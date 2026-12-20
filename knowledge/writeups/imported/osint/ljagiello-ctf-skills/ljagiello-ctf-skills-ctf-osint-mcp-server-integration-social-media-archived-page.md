# CTF OSINT - MCP Server Integration - Social Media & Archived Pages

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A83FE952510C156`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/tools-mcp.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/tools-mcp.md#social-media-archived-pages
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Key insight: a social site's profile JSON API is where the real intelligence is — IDs, exact timestamps, coordinates that the rendered HTML rounds off or omits. But browser_network_requests only *lists* the endpoints; the structured data comes from browser_network_request part="response-body". Take both steps, then pivot to username/metadata mining (see social-media.md and web-and-dns.md).

## Concept

Apply the documented Social Media & Archived Pages technique when a challenge shows the same pattern.

## Objective

Apply the documented Social Media & Archived Pages technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Key insight: a social site's profile JSON API is where the real intelligence is — IDs, exact timestamps, coordinates that the rendered HTML rounds off or omits. But browser_network
- Social Media & Archived Pages

## Phases

### analysis: Recognize Social Media & Archived Pages

Key insight: a social site's profile JSON API is where the real intelligence is — IDs, exact timestamps, coordinates that the rendered HTML rounds off or omits. But browser_network_requests only *lists* the endpoints; the structured data comes from browser_network_request part="response-body". Take both steps, then pivot to username/metadata mining (see social-media.md and web-and-dns.md).

### exploitation: Social Media & Archived Pages

Apply the documented social media & archived pages technique with challenge-specific parameters and inspect the result.

**Expected:** browser_navigate "https://web.archive.org/web/*/example.com"
browser_snapshot                # list all snapshots; open one to read content deleted from the live site
browser_navigate "https://example.com/@target"
browser_evaluate "() => document.body.innerText"   # bio, post timestamps, geotags
browser_network_requests static=false filter="/api/"   # find the profile JSON endpoint
browser_network_request index= part="response-body" # read the JSON itself

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/tools-mcp.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/tools-mcp.md#social-media-archived-pages

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
