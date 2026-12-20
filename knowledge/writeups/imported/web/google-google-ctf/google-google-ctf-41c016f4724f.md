# Game Arcade writeup by @terjanq

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F36E7A51F1E95B8C`
> Repository: google/google-ctf
> Original path: 2024/quals/web-game-arcade/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/web-game-arcade/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2024
**Difficulty:** 

## Description

GAME ARCADE &nbsp;&nbsp;&nbsp;&nbsp; [333pt] Hello Arcane Worrier! Are you ready, to break. the ARCADE. GAME. Note: The challenge does not require any brute-forcing or content-discovery. https://postviewer3-web.2024.ctfcompetition.com\ Solved by (14):\ Friendly Maltese Citizens, justCatTheFish, FluxFingers and more. Similarly to my other challenge, a player is welcomed with a Postviewer alike page that let them choose and play a game. Each game is rendered in a popup via shim located at https://-h641507400.scf.usercontent.goog/google-ctf/shim.html. This is a production shim that we use in our Google products. The goal of the challenge is to leak admin's password that's stored in localStorage

## Concept

GAME ARCADE &nbsp;&nbsp;&nbsp;&nbsp; [333pt] Hello Arcane Worrier! Are you ready, to break. the ARCADE. GAME. Note: The challenge does not require any brute-forcing or content-discovery. https://postviewer3-web.2024.ctfcompetition.com\ Solved by (14):\ Friendly Maltese Citizens, justCatTheFish, FluxFingers and more. Similarly to my other challenge, a player is welcomed with a Postviewer alike page that let them choose and play a game. Each game is rendered in a popup via shim located at https://-h641507400.scf.usercontent.goog/google-ctf/shim.html. This is a production shim that we use in our Google products. The goal of the challenge is to leak admin's password that's stored in localStorage

## Objective

Reproduce the documented solution for Game Arcade writeup by @terjanq and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hashing
- Guess the Password

## Tools

file

## Phases

### analysis: Hashing

File hash that's stored in the game's origin is calculated by the following formula: Unlike in the Postviewer v3 challenge, the hashing method should have been secure against any practical attacks. The origin at the end ensures that only an embedding page can talk with the shim. In the challenge, product is simply equal to google-ctf and salt is contents of a game to make them isolated from each other. The origin is challenge's page https://game-arcade-web.2024.ctfcompetition.com.

```js
sha256(product + "$@#|" + salt + "$@#|" + origin);
```

### analysis: Guess the Password

Admin plays Guess the Password game where they simply input a flag. The flag is then inserted into document.cookie and localStorage. It's important to note that admin uses a Firefox browser and the intended solution only works there. That's because it's not possible to set or read cookies in blob: documents in Chrome (why? no idea), which is a vital part of the challenge. The game also has a simple XSS sink coming from document.cookie. An XSS payload stored in the password would result in a popu

```js
let password = <REDACTED_SECRET>'password') || localStorage.getItem('password') || "okoń";
let correctPasswordSpan = document.createElement('span');
correctPasswordSpan.classList.add('correct');
correctPasswordSpan.innerHTML = password;
```

## Source

- Repository: `google/google-ctf`
- Path: `2024/quals/web-game-arcade/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/web-game-arcade/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
