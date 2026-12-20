# Google CTF 2018 - Shall We Play a Game?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A9573BEB06D83D56`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/android-app-pentesting/google-ctf-2018-shall-we-play-a-game.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/google-ctf-2018-shall-we-play-a-game.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Lets make the application call m() if the variable _this.o != 1000000_ to do so, just cange the condition: to: Follow the steps of pentest Android to recompile and sign the APK. Then, upload it to https://appetize.io/ and lets see what happens: Looks like the flag is written without being completely decrypted. Probably the m() function should be called 1000000 times. Other way to do this is to not change the instrucction but change the compared instructions: Another way is instead of comparing with 1000000, set the value to 1 so this.o is compared with 1: A forth way is to add an instruction to move to value of v9(1000000) to v0 _(this.o)_:

## Concept

Lets make the application call m() if the variable _this.o != 1000000_ to do so, just cange the condition: to: Follow the steps of pentest Android to recompile and sign the APK. Then, upload it to https://appetize.io/ and lets see what happens: Looks like the flag is written without being completely decrypted. Probably the m() function should be called 1000000 times. Other way to do this is to not change the instrucction but change the compared instructions: Another way is instead of comparing with 1000000, set the value to 1 so this.o is compared with 1: A forth way is to add an instruction to move to value of v9(1000000) to v0 _(this.o)_:

## Objective

Reproduce the documented solution for Google CTF 2018 - Shall We Play a Game? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Call m() the first time

## Tools

jadx

## Phases

### analysis: **Call m() the first time**

Lets make the application call m() if the variable _this.o != 1000000_ to do so, just cange the condition: to: Follow the steps of pentest Android to recompile and sign the APK. Then, upload it to https://appetize.io/ and lets see what happens: Looks like the flag is written without being completely decrypted. Probably the m() function should be called 1000000 times. Other way to do this is to not change the instrucction but change the compared instructions: Another way is instead of comparing w

**Expected:** if-ne v0, v9, :cond_2
...
if-eq v0, v9, :cond_2

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/android-app-pentesting/google-ctf-2018-shall-we-play-a-game.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/google-ctf-2018-shall-we-play-a-game.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
