# ASIS Cyber Security Contest Finals 2014: Echo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9BF2BA6720299CB2`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/echo/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/echo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s connect to the service: The service seems to just echo whatever we send it: When the word flag is used, the service sends an additional response: When exactly two characters are sent, you get yet another response: After a lot of trial and error, we discover that the server responds ‘Perfect!’ the first time you send hi in the session: We wrote a script that sends every possible combination of two printable ASCII characters to the service, and let it run for a while. Apparently this is the order of messages the service expected (i.e. you get the ‘Perfect!’ response for each of these if you enter them in this order): This gave us the flag except for the last digit. But since we know it’s

## Concept

Let’s connect to the service: The service seems to just echo whatever we send it: When the word flag is used, the service sends an additional response: When exactly two characters are sent, you get yet another response: After a lot of trial and error, we discover that the server responds ‘Perfect!’ the first time you send hi in the session: We wrote a script that sends every possible combination of two printable ASCII characters to the service, and let it run for a while. Apparently this is the order of messages the service expected (i.e. you get the ‘Perfect!’ response for each of these if you enter them in this order): This gave us the flag except for the last digit. But since we know it’s

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Echo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat

## Phases

### analysis: Write-up

Let’s connect to the service: The service seems to just echo whatever we send it: When the word flag is used, the service sends an additional response: When exactly two characters are sent, you get yet another response: After a lot of trial and error, we discover that the server responds ‘Perfect!’ the first time you send hi in the session: We wrote a script that sends every possible combination of two printable ASCII characters to the service, and let it run for a while. Apparently this is the

```bash
nc asis-ctf.ir 12433
Go Ahead and find flag :D
```

### analysis: Write-up (command 2)

Let’s connect to the service: The service seems to just echo whatever we send it: When the word flag is used, the service sends an additional response: When exactly two characters are sent, you get yet another response: After a lot of trial and error, we discover that the server responds ‘Perfect!’ the first time you send hi in the session: We wrote a script that sends every possible combination of two printable ASCII characters to the service, and let it run for a while. Apparently this is the

```bash
nc asis-ctf.ir 12433
Go Ahead and find flag :D
a # ← our input
a # ← response
b
b
```

### analysis: Write-up (command 3)

Let’s connect to the service: The service seems to just echo whatever we send it: When the word flag is used, the service sends an additional response: When exactly two characters are sent, you get yet another response: After a lot of trial and error, we discover that the server responds ‘Perfect!’ the first time you send hi in the session: We wrote a script that sends every possible combination of two printable ASCII characters to the service, and let it run for a while. Apparently this is the

```bash
nc asis-ctf.ir 12433
Go Ahead and find flag :D
flag
flag
Kidding Me!
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/echo/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/echo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
