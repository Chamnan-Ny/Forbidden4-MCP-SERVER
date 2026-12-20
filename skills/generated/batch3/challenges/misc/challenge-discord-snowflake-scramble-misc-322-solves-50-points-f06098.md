---
id: challenge-discord-snowflake-scramble-misc-322-solves-50-points-f06098
name: Discord Snowflake Scramble (misc, 322 solves, 50 points)
description: You are given a link to a discord server https://discord.com/channels/1156647699362361364/1156648139516817519/1156648284237074552. When clicking the link you are taken to a server with all channels blurred out and a message. I tried creating a join link using dicsordAPI but was not successful. https://discord.com/oauth2/authorize?client_id=1156647699362361364/1156648139516817519/1156648284237074552&scope=bot&permissions=66560 Use the discord widget to embed discord into your website, replace your client ID with the challenge discord ID https://www.remote.tools/remote-work/discord-widget Paste 
category: misc
triggers: [discord snowflake scramble misc 322 solves 50 points, general, 2023 huntress ct, discord, snowflake, scramble, misc, solves, points]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-56b6b687422e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Discord Snowflake Scramble (misc, 322 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-56b6b687422e.json` (`TECH-5EEFC92269B5D8D8`)
**Source validation:** `imported`

## When to use

- Discord Snowflake Scramble (misc, 322 solves, 50 points)
- general
- 2023 Huntress Ct

## Steps

### 1. Solution

You are given a link to a discord server https://discord.com/channels/1156647699362361364/1156648139516817519/1156648284237074552. When clicking the link you are taken to a server with all channels blurred out and a message. I tried creating a join link using dicsordAPI but was not successful. https://discord.com/oauth2/authorize?client_id=1156647699362361364/1156648139516817519/1156648284237074552&scope=bot&permissions=66560 Use the discord widget to embed discord into your website, replace you Documented artifact:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
