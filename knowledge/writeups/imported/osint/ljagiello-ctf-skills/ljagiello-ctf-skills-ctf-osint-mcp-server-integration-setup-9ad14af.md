# CTF OSINT - MCP Server Integration - Setup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE1DB04AB144F787`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/tools-mcp.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/tools-mcp.md#setup
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Repository: https://github.com/microsoft/playwright-mcp (Apache-2.0, official Microsoft, tested v0.0.78+).

## Concept

Apply the documented Setup technique when a challenge shows the same pattern.

## Objective

Apply the documented Setup technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Repository: https://github.com/microsoft/playwright-mcp (Apache-2.0, official Microsoft, tested v0.0.78+).
- Setup

## Tools

file

## Phases

### analysis: Recognize Setup

Repository: https://github.com/microsoft/playwright-mcp (Apache-2.0, official Microsoft, tested v0.0.78+).

### exploitation: Setup

Apply the documented setup technique with challenge-specific parameters and inspect the result.

```bash
npx @playwright/mcp@latest        # most MCP clients auto-launch this
# The browser binary is a separate download; without it every call errors with
# 'Browser "chrome-for-testing" is not installed':
npx @playwright/mcp@latest install-browser chrome-for-testing
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/tools-mcp.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/tools-mcp.md#setup

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
