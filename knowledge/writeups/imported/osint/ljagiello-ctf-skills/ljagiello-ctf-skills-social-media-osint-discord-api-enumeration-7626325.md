# Social Media OSINT - Discord API Enumeration

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6EDB1B9849163E8F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/social-media.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/social-media.md#discord-api-enumeration
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `metadata_osint`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Insanity 1 & 2, 0xFun 2026): Flags hidden in Discord server metadata not visible in normal UI.

## Concept

Apply the documented Discord API Enumeration technique when a challenge shows the same pattern.

## Objective

Apply the documented Discord API Enumeration technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- (Insanity 1 & 2, 0xFun 2026): Flags hidden in Discord server metadata not visible in normal UI.
- Discord API Enumeration

## Tools

curl

## Phases

### analysis: Recognize Discord API Enumeration

(Insanity 1 & 2, 0xFun 2026): Flags hidden in Discord server metadata not visible in normal UI.

### exploitation: Discord API Enumeration

Apply the documented discord api enumeration technique with challenge-specific parameters and inspect the result.

```bash
# Enumerate with user token
TOKEN="
# List roles
curl -H "Authorization: $TOKEN" "https://discord.com/api/v10/guilds/GUILD_ID/roles"
# List emojis
curl -H "Authorization: $TOKEN" "https://discord.com/api/v10/guilds/GUILD_ID/emojis"
# Search messages
curl -H "Authorization: $TOKEN" "https://discord.com/api/v10/guilds/GUILD_ID/messages/search?content=flag"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/social-media.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/social-media.md#discord-api-enumeration

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
