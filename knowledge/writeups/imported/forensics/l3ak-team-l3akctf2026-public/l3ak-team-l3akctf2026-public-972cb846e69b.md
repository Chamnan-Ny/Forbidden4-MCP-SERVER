# L3ak APT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7C611B2AFA069984`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: forensics/L3ak-APT/solution/solution.pdf
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/forensics/L3ak-APT/solution/solution.pdf
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

1. Triage C:\Users\Max\AppData\Roaming and locate the Discord folder. 2. Parse Cache_Data with ChromeCacheView; filter on the channels/* URL to recover the attacker chat. 3. Follow the chat to %AppData%\Roaming\uTorrent; open a .torrent and download the password-protected archive. 4. Use the Discord clue to reach Telegram; message @helper123_app_bot with "gime" to get the password. 5. Extract the archive, open important files\Projects\media, and recover the flag from the correct image.

## Concept

1. Triage C:\Users\Max\AppData\Roaming and locate the Discord folder. 2. Parse Cache_Data with ChromeCacheView; filter on the channels/* URL to recover the attacker chat. 3. Follow the chat to %AppData%\Roaming\uTorrent; open a .torrent and download the password-protected archive. 4. Use the Discord clue to reach Telegram; message @helper123_app_bot with "gime" to get the password. 5. Extract the archive, open important files\Projects\media, and recover the flag from the correct image.

## Objective

Reproduce the documented solution for L3ak APT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution summary:

## Tools

file

## Phases

### exploitation: Solution summary:

1. Triage C:\Users\Max\AppData\Roaming and locate the Discord folder. 2. Parse Cache_Data with ChromeCacheView; filter on the channels/* URL to recover the attacker chat. 3. Follow the chat to %AppData%\Roaming\uTorrent; open a .torrent and download the password-protected archive. 4. Use the Discord clue to reach Telegram; message @helper123_app_bot with "gime" to get the password. 5. Extract the archive, open important files\Projects\media, and recover the flag from the correct image.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `forensics/L3ak-APT/solution/solution.pdf`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/forensics/L3ak-APT/solution/solution.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
