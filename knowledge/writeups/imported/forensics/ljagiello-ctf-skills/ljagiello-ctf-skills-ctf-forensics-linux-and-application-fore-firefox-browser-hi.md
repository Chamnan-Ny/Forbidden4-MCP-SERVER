# CTF Forensics - Linux and Application Forensics - Firefox Browser History (places.sqlite)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3FEBCAA88FC8FFB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/linux-forensics.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#firefox-browser-history-placessqlite
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Browser Wowser): Flag hidden in browser history URLs.

## Concept

Apply the documented Firefox Browser History (places.sqlite) technique when a challenge shows the same pattern.

## Objective

Apply the documented Firefox Browser History (places.sqlite) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Browser Wowser): Flag hidden in browser history URLs.
- Firefox Browser History (places.sqlite)

## Tools

strings

## Phases

### analysis: Recognize Firefox Browser History (places.sqlite)

(Browser Wowser): Flag hidden in browser history URLs.

### exploitation: Firefox Browser History (places.sqlite)

Apply the documented firefox browser history (places.sqlite) technique with challenge-specific parameters and inspect the result.

```bash
# Quick method
strings places.sqlite | grep -i "flag\|MetaCTF"

# Proper forensic method
sqlite3 places.sqlite "SELECT url FROM moz_places WHERE url LIKE '%flag%'"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/linux-forensics.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#firefox-browser-history-placessqlite

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
