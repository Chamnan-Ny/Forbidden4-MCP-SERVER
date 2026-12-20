---
id: social-media-osint-discord-api-enumeration
name: Social Media OSINT - Discord API Enumeration
description: (Insanity 1 & 2, 0xFun 2026): Flags hidden in Discord server metadata not visible in normal UI.
category: osint
triggers: [discord api enumeration, metadata_osint, osint, social, media, discord, api, enumeration]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: ljagiello-ctf-skills-social-media-osint-discord-api-enumeration-7626325
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Social Media OSINT - Discord API Enumeration

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-social-media-osint-discord-api-enumeration-7626325.json` (`TECH-6EDB1B9849163E8F`)
**Source validation:** `imported`

## When to use

- Discord API Enumeration
- metadata_osint
- osint

## Steps

### 1. Recognize Discord API Enumeration

(Insanity 1 & 2, 0xFun 2026): Flags hidden in Discord server metadata not visible in normal UI.

### 2. Discord API Enumeration

Apply the documented discord api enumeration technique with challenge-specific parameters and inspect the result.

```bash
# Enumerate with user token
TOKEN="
# List roles
curl -H "Authorization=<REDACTED_SECRET>" "https://discord.com/api/v10/guilds/GUILD_ID/roles"
# List emojis
curl -H "Authorization=<REDACTED_SECRET>" "https://discord.com/api/v10/guilds/GUILD_ID/emojis"
# Search messages
curl -H "Authorization=<REDACTED_SECRET>" "https://discord.com/api/v10/guilds/GUILD_ID/messages/search?content=flag"
```

## Placeholders to review

`TOKEN`, `GUILD_ID`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
