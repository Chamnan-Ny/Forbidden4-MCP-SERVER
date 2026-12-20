# router

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6720B0D17EAF6078`
> Repository: Nautilus-Institute/quals-2022
> Original path: router/README.md
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/router/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Quals 2022
**Difficulty:** 

## Description

Dumb default credentials. Authentication can be bypassed by setting "username" in cookies. /ping does not properly check the boundary of offset. The main executable can be leaked using this vulnerability. The random seed can also be leaked this way.

## Concept

Dumb default credentials. Authentication can be bypassed by setting "username" in cookies. /ping does not properly check the boundary of offset. The main executable can be leaked using this vulnerability. The random seed can also be leaked this way.

## Objective

Reproduce the documented solution for router and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Description on the scoreboard
- Description on the scoreboard (command 2)

## Tools

file

## Phases

### analysis: Description on the scoreboard

Flag 1 Flag 2 Flag 3

Documented artifact:
The flag is in the RAM. You are lucky that a router does not have that much RAM!

Leak it.

Updating the router's firmware will possibly brick the router and will *not* get you this flag.
Don't do it.

**Expected:** Update the router. As a reward, you are now allowed to read `/flag3`.

### analysis: Description on the scoreboard (command 2)

Flag 1 Flag 2 Flag 3

Documented artifact:
The flag is still in the RAM.

Reverse some bytes and get the flag.

Again, updating the router's firmware will possibly brick the router and will *not* get you this flag.
Don't ruin the game for other players!

**Expected:** Update the router. As a reward, you are now allowed to read `/flag3`.

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `router/README.md`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/router/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
