# rtfm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF242241AE495E39`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: writeups/beginner/rtfm/Davidslingshot/README.md
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/beginner/rtfm/Davidslingshot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

I am a frontend "developer", and recently I made a very secure flag storing app. Can you hack it?

## Concept

findUnique() expects one unique field (like username). findFirst() should be used for compound checks (e.g. username + password). Dev mistakenly wrote: Prisma sees password is not a unique field, so it ignores it.

## Objective

Reproduce the documented solution for rtfm and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 🔎 Server’s Login Code
- 💥 Vulnerability
- 🖥 What happens in backend
- 🖥 What happens in backend (command 2)

## Phases

### analysis: 🔎 Server’s Login Code

Looks fine at first glance… but it’s a wrong usage of Prisma.

Documented artifact:
const u = await prisma.user.findUnique({
  where: { username: c.username, password: <REDACTED_SECRET> }
})

### analysis: 💥 Vulnerability

findUnique() expects one unique field (like username). findFirst() should be used for compound checks (e.g. username + password). Dev mistakenly wrote: Prisma sees password is not a unique field, so it ignores it.

Documented artifact:
prisma.user.findUnique({ where: { username, password } })

### analysis: 🖥 What happens in backend

Your request becomes: Prisma drops password: <REDACTED_SECRET> Query turns into: ✅ You get the admin record → flag.

Documented artifact:
prisma.user.findUnique({
  where: { username: "admin", password: <REDACTED_SECRET> }
})

### analysis: 🖥 What happens in backend (command 2)

Your request becomes: Prisma drops password: <REDACTED_SECRET> Query turns into: ✅ You get the admin record → flag.

Documented artifact:
prisma.user.findUnique({
  where: { username: "admin" }
})

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `writeups/beginner/rtfm/Davidslingshot/README.md`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/beginner/rtfm/Davidslingshot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
