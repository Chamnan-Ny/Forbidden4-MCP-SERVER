# CTF Web - Auth & Access Control Attacks (Part 2) - nodeprep.prepare Homograph Username Collision (HCTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AAD38BE3F25D9FBC`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/auth-and-access-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access-2.md#nodeprepprepare-homograph-username-collision-hctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Registration calls Node's node-xmpp-server nodeprep.prepare(username) which runs RFC-3491/Stringprep normalization. Unicode characters like ᴬ (U+1D2C Modifier Letter Capital A) normalize to ASCII A, then the existing user lookup finds the already-registered admin. Register ᴬdmin with any password, and the lookup returns the real admin row — set a new password via a password-reset flow.

## Concept

Apply the documented nodeprep.prepare Homograph Username Collision (HCTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented nodeprep.prepare Homograph Username Collision (HCTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Registration calls Node's node-xmpp-server nodeprep.prepare(username) which runs RFC-3491/Stringprep normalization. Unicode characters like ᴬ (U+1D2C Modifier Letter Capital A) nor
- nodeprep.prepare Homograph Username Collision (HCTF 2018)

## Phases

### analysis: Recognize nodeprep.prepare Homograph Username Collision (HCTF 2018)

Registration calls Node's node-xmpp-server nodeprep.prepare(username) which runs RFC-3491/Stringprep normalization. Unicode characters like ᴬ (U+1D2C Modifier Letter Capital A) normalize to ASCII A, then the existing user lookup finds the already-registered admin. Register ᴬdmin with any password, and the lookup returns the real admin row — set a new password via a password-reset flow.

### exploitation: nodeprep.prepare Homograph Username Collision (HCTF 2018)

Apply the documented nodeprep.prepare homograph username collision (hctf 2018) technique with challenge-specific parameters and inspect the result.

**Expected:** username: \u1D2Cdmin   # ᴬdmin
nodeprep.prepare("ᴬdmin") == "admin"

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/auth-and-access-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access-2.md#nodeprepprepare-homograph-username-collision-hctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
