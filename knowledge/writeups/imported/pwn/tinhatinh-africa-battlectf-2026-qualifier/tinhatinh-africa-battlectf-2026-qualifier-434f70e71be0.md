# Discord — Flag in the pinned rules post

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16E5CE5EAEAA6245`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: DISCORD.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/DISCORD.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

The card on ctf.bugpwn.com carries nothing but the title Discord, 4 points, no description, no file, no service. The title and the flag input box are the entire statement; challenge-modal.png captures the card exactly as it opened. The objective therefore is to locate the battleCTF 2026 Qualifier Discord on your own and read the flag from inside it.

## Concept

The platform footer links to linktr.ee/bugpwn, which lists the Discord invite. The public invite API identifies the server and destination channel. Other lookup attempts are recorded in notes.md.

## Objective

Reproduce the documented solution for Discord — Flag in the pinned rules post and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)
- Result

## Tools

curl, file, git

## Phases

### exploitation: Solution

Step 1 - From the card to the official link source. CTFtime describes the event as "A technical CTF by BUG|PWN" and gives the website ctf.bugpwn.com. Read every outbound link on the platform page: The linktr.ee/bugpwn footer link provides the organiser’s invite source. Step 2 - Read the Linktree when the local connection is reset. linktr.ee is unreachable from the solving environment: curl returns HTTP 000 and the headless browser reports ERR_CONNECTION_RESET, while other domains still work, so

```bash
curl -sL -A "Mozilla/5.0" https://ctf.bugpwn.com/ | grep -oiE 'href="[^"]+"' | sort -u | grep -viE 'static|assets'
```

**Expected:** href="/"
href="/challenges"
href="/confirm?flow=init"
href="/login"
href="/register"
href="/rules"
href="/scoreboard"
href="/users"
href="https://ctfd.io"
href="https://linktr.ee/bugpwn"
...
8-# BUG|PWN Team
14:[My community Discord Server • Free to join](https://discord.gg/WvUrypNDv)

### exploitation: Solution (command 2)

Step 1 - From the card to the official link source. CTFtime describes the event as "A technical CTF by BUG|PWN" and gives the website ctf.bugpwn.com. Read every outbound link on the platform page: The linktr.ee/bugpwn footer link provides the organiser’s invite source. Step 2 - Read the Linktree when the local connection is reset. linktr.ee is unreachable from the solving environment: curl returns HTTP 000 and the headless browser reports ERR_CONNECTION_RESET, while other domains still work, so

```bash
curl -sL "https://r.jina.ai/https://linktr.ee/bugpwn" | grep -n -i -B6 -A6 "discord"
```

**Expected:** href="/"
href="/challenges"
href="/confirm?flow=init"
href="/login"
href="/register"
href="/rules"
href="/scoreboard"
href="/users"
href="https://ctfd.io"
href="https://linktr.ee/bugpwn"
...
8-# BUG|PWN Team
14:[My community Discord Server • Free to join](https://discord.gg/WvUrypNDv)

### exploitation: Solution (command 3)

Step 1 - From the card to the official link source. CTFtime describes the event as "A technical CTF by BUG|PWN" and gives the website ctf.bugpwn.com. Read every outbound link on the platform page: The linktr.ee/bugpwn footer link provides the organiser’s invite source. Step 2 - Read the Linktree when the local connection is reset. linktr.ee is unreachable from the solving environment: curl returns HTTP 000 and the headless browser reports ERR_CONNECTION_RESET, while other domains still work, so

```bash
curl -s -A "Mozilla/5.0" "https://discord.com/api/v9/invites/WvUrypNDv?with_counts=true&with_expiration=true"
```

**Expected:** href="/"
href="/challenges"
href="/confirm?flow=init"
href="/login"
href="/register"
href="/rules"
href="/scoreboard"
href="/users"
href="https://ctfd.io"
href="https://linktr.ee/bugpwn"
...
8-# BUG|PWN Team
14:[My community Discord Server • Free to join](https://discord.gg/WvUrypNDv)

### analysis: Result

Recovered by reading the rules post directly in #announcements of the BattleCTF server (discord.gg/WvUrypNDv); screenshot in discord-announcements.png. The flag was submitted to ctf.bugpwn.com and accepted; challenge-modal.png shows the card before the flag was entered.

**Expected:** <REDACTED_FLAG>

### analysis: Reproduce

Requires: Git Bash on Windows, curl, and a Discord account that has joined the server. The invite is time-limited — code WvUrypNDv expires at 2026-10-28T14:30:16+00:00; after that, pull a fresh code from linktr.ee/bugpwn following Step 2. Or manually, three commands: The last step — reading #announcements — is a manual action with no corresponding command.

```bash
cd "discord"
bash repro.sh
```

### analysis: Reproduce (command 2)

Requires: Git Bash on Windows, curl, and a Discord account that has joined the server. The invite is time-limited — code WvUrypNDv expires at 2026-10-28T14:30:16+00:00; after that, pull a fresh code from linktr.ee/bugpwn following Step 2. Or manually, three commands: The last step — reading #announcements — is a manual action with no corresponding command.

```bash
curl -sL -A "Mozilla/5.0" https://ctf.bugpwn.com/ | grep -oiE 'href="[^"]+"' | sort -u
curl -sL "https://r.jina.ai/https://linktr.ee/bugpwn" | grep -n -i "discord"
curl -s -A "Mozilla/5.0" "https://discord.com/api/v9/invites/WvUrypNDv?with_counts=true" | head -c 400
```

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `DISCORD.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/DISCORD.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
