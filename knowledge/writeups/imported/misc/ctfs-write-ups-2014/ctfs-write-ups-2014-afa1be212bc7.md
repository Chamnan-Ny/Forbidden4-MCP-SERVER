# Hack.lu CTF 2014: Barmixer Bot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E151312E910170A`
> Repository: ctfs/write-ups-2014
> Original path: hack-lu-ctf-2014/barmixer-bot/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/barmixer-bot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hack Lu CTF 2014
**Difficulty:** 

## Description

In the #hacklu-saloon channel on Freenode is a bot with operator privileges named barmixer-bot (later barmixing-bot). Let’s send him a private message: That #hacklu-secret-channel sure looks interesting. Sadly it’s not possible to just /join it, as it’s an invite-only channel. Some testing reveals that the bot’s !base64d functionality can be exploited. By letting the bot decode a multi-line message, remote IRC command execution is possible. Let’s use this to trick the bot into inviting us to the secret channel: Let’s feed this message to the bot for decoding: Joining #hacklu-secret-channel reveals the flag in the topic: The flag is GfeBNmN5XjwDvQB64qoqaEEeYogk4rGH3ikZ0qtc3B3HKLDoAH.

## Concept

In the #hacklu-saloon channel on Freenode is a bot with operator privileges named barmixer-bot (later barmixing-bot). Let’s send him a private message: That #hacklu-secret-channel sure looks interesting. Sadly it’s not possible to just /join it, as it’s an invite-only channel. Some testing reveals that the bot’s !base64d functionality can be exploited. By letting the bot decode a multi-line message, remote IRC command execution is possible. Let’s use this to trick the bot into inviting us to the secret channel: Let’s feed this message to the bot for decoding: Joining #hacklu-secret-channel reveals the flag in the topic: The flag is GfeBNmN5XjwDvQB64qoqaEEeYogk4rGH3ikZ0qtc3B3HKLDoAH.

## Objective

Reproduce the documented solution for Hack.lu CTF 2014: Barmixer Bot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Phases

### analysis: Write-up

In the #hacklu-saloon channel on Freenode is a bot with operator privileges named barmixer-bot (later barmixing-bot). Let’s send him a private message: That #hacklu-secret-channel sure looks interesting. Sadly it’s not possible to just /join it, as it’s an invite-only channel. Some testing reveals that the bot’s !base64d functionality can be exploited. By letting the bot decode a multi-line message, remote IRC command execution is possible. Let’s use this to trick the bot into inviting us to the

Documented artifact:
13:36  !help
13:36  Send messages to the bot or the channel starting with an exclamation mark. Known commands are list, status, karma, math, base64, base64d, rot13, ping, hack, request, list
13:36  !list
13:36  Not implemented ;-)
13:36  !status
13:36  My name is barmixing-bot, my uptime is 3 hours 7 minutes and 18 seconds. I am on the following channels: #hacklu-saloon, #hacklu-secret-channel

**Expected:** FLAG: GfeBNmN5XjwDvQB64qoqaEEeYogk4rGH3ikZ0qtc3B3HKLDoAH

### analysis: Write-up (command 2)

In the #hacklu-saloon channel on Freenode is a bot with operator privileges named barmixer-bot (later barmixing-bot). Let’s send him a private message: That #hacklu-secret-channel sure looks interesting. Sadly it’s not possible to just /join it, as it’s an invite-only channel. Some testing reveals that the bot’s !base64d functionality can be exploited. By letting the bot decode a multi-line message, remote IRC command execution is possible. Let’s use this to trick the bot into inviting us to the

```bash
printf "hi\r\nINVITE mathiasbynens #hacklu-secret-channel" | base64
aGkNCklOVklURSBtYXRoaWFzYnluZW5zICNoYWNrbHUtc2VjcmV0LWNoYW5uZWw=
```

**Expected:** FLAG: GfeBNmN5XjwDvQB64qoqaEEeYogk4rGH3ikZ0qtc3B3HKLDoAH

### analysis: Write-up (command 3)

In the #hacklu-saloon channel on Freenode is a bot with operator privileges named barmixer-bot (later barmixing-bot). Let’s send him a private message: That #hacklu-secret-channel sure looks interesting. Sadly it’s not possible to just /join it, as it’s an invite-only channel. Some testing reveals that the bot’s !base64d functionality can be exploited. By letting the bot decode a multi-line message, remote IRC command execution is possible. Let’s use this to trick the bot into inviting us to the

Documented artifact:
13:37  !base64d aGkNCklOVklURSBtYXRoaWFzYnluZW5zICNoYWNrbHUtc2VjcmV0LWNoYW5uZWw=
13:37  hi
13:37 ** You have been invited to #hacklu-secret-channel by barmixing-bot

**Expected:** FLAG: GfeBNmN5XjwDvQB64qoqaEEeYogk4rGH3ikZ0qtc3B3HKLDoAH

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hack-lu-ctf-2014/barmixer-bot/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/barmixer-bot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
