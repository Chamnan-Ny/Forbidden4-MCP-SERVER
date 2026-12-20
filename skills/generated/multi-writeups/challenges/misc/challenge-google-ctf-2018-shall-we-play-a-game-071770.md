---
id: challenge-google-ctf-2018-shall-we-play-a-game-071770
name: Google CTF 2018 - Shall We Play a Game?
description: Lets make the application call m() if the variable _this.o != 1000000_ to do so, just cange the condition: to: Follow the steps of pentest Android to recompile and sign the APK. Then, upload it to https://appetize.io/ and lets see what happens: Looks like the flag is written without being completely decrypted. Probably the m() function should be called 1000000 times. Other way to do this is to not change the instrucction but change the compared instructions: Another way is instead of comparing with 1000000, set the value to 1 so this.o is compared with 1: A forth way is to add an instruction t
category: misc
triggers: [google ctf 2018 - shall we play a game, general, unknown, google, ctf, shall, play, game]
tools: [jadx]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-03ab293e3862
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Google CTF 2018 - Shall We Play a Game?

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-03ab293e3862.json` (`TECH-A9573BEB06D83D56`)
**Source validation:** `imported`

## When to use

- Google CTF 2018 - Shall We Play a Game?
- general
- Unknown

## Steps

### 1. **Call m() the first time**

Lets make the application call m() if the variable _this.o != 1000000_ to do so, just cange the condition: to: Follow the steps of pentest Android to recompile and sign the APK. Then, upload it to https://appetize.io/ and lets see what happens: Looks like the flag is written without being completely decrypted. Probably the m() function should be called 1000000 times. Other way to do this is to not change the instrucction but change the compared instructions: Another way is instead of comparing w

**Expected:** if-ne v0, v9, :cond_2 ... if-eq v0, v9, :cond_2

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
