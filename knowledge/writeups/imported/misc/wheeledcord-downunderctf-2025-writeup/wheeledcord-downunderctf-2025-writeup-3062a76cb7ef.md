# trusted

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26FA4B24BA2C24A6`
> Repository: WheeledCord/DownUnderCTF-2025-Writeup
> Original path: trusted/WRITEUP.md
> Source: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/trusted/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

trusted ======= admin panel challenge, continuation of horoscopes challenge mentions an unfinished admin panel and that connection info is inside the server but we can't get in. since it's a horoscopes continuation, we already know how to access the gemini capsule. from the horoscopes community hub, found the access port is 30063. also grabbed the daily authentication phrase from the survival page: tried connecting to the gemini server but there's no proper TLS setup so had to use raw netcat: got back an admin panel page that's "under construction" but mentions if you're the admin you should login with a link to password_protected.gmi: tried connecting to password_protected.gmi and it responds with status 11 (sensitive input required) asking for the authentication phrase: this is gemini's way of requesting sensitive input from the client. since we can't properly load the page due to the

## Concept

trusted ======= admin panel challenge, continuation of horoscopes challenge mentions an unfinished admin panel and that connection info is inside the server but we can't get in. since it's a horoscopes continuation, we already know how to access the gemini capsule. from the horoscopes community hub, found the access port is 30063. also grabbed the daily authentication phrase from the survival page: tried connecting to the gemini server but there's no proper TLS setup so had to use raw netcat: got back an admin panel page that's "under construction" but mentions if you're the admin you should login with a link to password_protected.gmi: tried connecting to password_protected.gmi and it responds with status 11 (sensitive input required) asking for the authentication phrase: this is gemini's way of requesting sensitive input from the client. since we can't properly load the page due to the

## Objective

Reproduce the documented solution for trusted and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Today's authentication phrase: "Moonlight reflects twice on still water"
Response: "But+ripples+show=truth%in motion"

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
nc localhost 30063
gemini://localhost:30063/
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
# Admin Panel

This page is under construction!

If you are the admin, you should login
=> password_protected.gmi Login

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** 11 Moonlight reflects twice on still water

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
/password_protected.gmi?But%2Bripples%2Bshow%3Dtruth%25in+motion
```

## Source

- Repository: `WheeledCord/DownUnderCTF-2025-Writeup`
- Path: `trusted/WRITEUP.md`
- Commit: `0b5d25fadda7a8e17ec3c153c3a66d22c721fab7`
- URL: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/trusted/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
