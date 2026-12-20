# Discord Snowflake Scramble (misc, 322 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5EEFC92269B5D8D8`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_huntress_ct/misc_discord_snowflake_scramble/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_huntress_ct/misc_discord_snowflake_scramble/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 Huntress Ct
**Difficulty:** 

## Description

You are given a link to a discord server https://discord.com/channels/1156647699362361364/1156648139516817519/1156648284237074552. When clicking the link you are taken to a server with all channels blurred out and a message. I tried creating a join link using dicsordAPI but was not successful. https://discord.com/oauth2/authorize?client_id=1156647699362361364/1156648139516817519/1156648284237074552&scope=bot&permissions=66560 Use the discord widget to embed discord into your website, replace your client ID with the challenge discord ID https://www.remote.tools/remote-work/discord-widget Paste the code into html-online to get a preview. Click the Join Server button to join the discord server

## Concept

You are given a link to a discord server https://discord.com/channels/1156647699362361364/1156648139516817519/1156648284237074552. When clicking the link you are taken to a server with all channels blurred out and a message. I tried creating a join link using dicsordAPI but was not successful. https://discord.com/oauth2/authorize?client_id=1156647699362361364/1156648139516817519/1156648284237074552&scope=bot&permissions=66560 Use the discord widget to embed discord into your website, replace your client ID with the challenge discord ID https://www.remote.tools/remote-work/discord-widget Paste the code into html-online to get a preview. Click the Join Server button to join the discord server

## Objective

Reproduce the documented solution for Discord Snowflake Scramble (misc, 322 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

You are given a link to a discord server https://discord.com/channels/1156647699362361364/1156648139516817519/1156648284237074552. When clicking the link you are taken to a server with all channels blurred out and a message. I tried creating a join link using dicsordAPI but was not successful. https://discord.com/oauth2/authorize?client_id=1156647699362361364/1156648139516817519/1156648284237074552&scope=bot&permissions=66560 Use the discord widget to embed discord into your website, replace you

Documented artifact:

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_huntress_ct/misc_discord_snowflake_scramble/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_huntress_ct/misc_discord_snowflake_scramble/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
