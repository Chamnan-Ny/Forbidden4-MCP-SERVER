# CTF Reverse - Platform & Framework-Specific Techniques - Roblox Place File Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E461840C2D5D6D8D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-platforms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#roblox-place-file-analysis
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(MazeRunna, 0xFun 2026): Roblox game with flag hidden in older version; latest version contains decoy.

## Concept

Apply the documented Roblox Place File Analysis technique when a challenge shows the same pattern.

## Objective

Apply the documented Roblox Place File Analysis technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (MazeRunna, 0xFun 2026): Roblox game with flag hidden in older version; latest version contains decoy.
- Roblox Place File Analysis

## Tools

curl

## Phases

### analysis: Recognize Roblox Place File Analysis

(MazeRunna, 0xFun 2026): Roblox game with flag hidden in older version; latest version contains decoy.

### exploitation: Roblox Place File Analysis

Apply the documented roblox place file analysis technique with challenge-specific parameters and inspect the result.

```bash
# Extract placeId and universeId from game page HTML
# Query each version (requires .ROBLOSECURITY cookie):
curl -H "Cookie: .ROBLOSECURITY=..." \
  "https://assetdelivery.roblox.com/v2/assetId/{placeId}/version/1"
# Download location URL → place_v1.rbxlbin
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-platforms.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#roblox-place-file-analysis

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
