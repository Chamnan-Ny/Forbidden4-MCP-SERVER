# Social Media OSINT - Gaming Platform OSINT / MMO Character Lookup (CSAW CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2EF1E2F92F8EF052`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/social-media.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/social-media.md#gaming-platform-osint-mmo-character-lookup-csaw-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

CTF OSINT challenges may require looking up game characters, guilds, or profiles across MMO platforms.

## Concept

Apply the documented Gaming Platform OSINT / MMO Character Lookup (CSAW CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Gaming Platform OSINT / MMO Character Lookup (CSAW CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- CTF OSINT challenges may require looking up game characters, guilds, or profiles across MMO platforms.
- Gaming Platform OSINT / MMO Character Lookup (CSAW CTF 2016)

## Phases

### analysis: Recognize Gaming Platform OSINT / MMO Character Lookup (CSAW CTF 2016)

CTF OSINT challenges may require looking up game characters, guilds, or profiles across MMO platforms.

### exploitation: Gaming Platform OSINT / MMO Character Lookup (CSAW CTF 2016)

Apply the documented gaming platform osint / mmo character lookup (csaw ctf 2016) technique with challenge-specific parameters and inspect the result.

**Expected:** # World of Warcraft character/guild lookup:
# - Blizzard API: https://develop.battle.net/documentation/world-of-warcraft
# - WoW Progress: https://www.wowprogress.com
# - Raider.IO: https://raider.io
# Search: guild name + realm name (e.g., "Blackfathom Deep Dish" on US-Turalyon)

# Steam profile search:
# - steamcommunity.com/id/[username]
# - steamid.io for SteamID lookups

# Minecraft player lookup:
# - NameMC: https://namemc.com
# - Shows skin, name history, servers

# Discord user lookup:
# - discord.id for user/server lookups
# - Bot: UserInfo for detailed profiles

# Gaming OSINT chain pattern:
# 1. Blog/Twitter mentions guild or game name
# 2. Look up guild on game-specific tracker site
# 3. Find character name from guild roster
# 4. Character name may be used on other platforms
# 5. Cross-reference with other OSINT findings

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/social-media.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/social-media.md#gaming-platform-osint-mmo-character-lookup-csaw-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
