# OBJECTIVE 16 - Elf Hunt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5786E65A5E114EB0`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2023
> Original path: OBJECTIVE 16 - Elf Hunt .md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2016%20-%20Elf%20Hunt%20.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** SANS Holiday Hack Challenge 2023
**Difficulty:** 

## Description

_Completed by 14.56% of challenge participants_

## Concept

_Completed by 14.56% of challenge participants_

## Objective

_Completed by 14.56% of challenge participants_

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :

## Tools

cyberchef

## Phases

### analysis: PROCEDURE :

The hints make this one quite straightforward to complete. Upon loading the game and opening developer tools we see that we are given a cookie called ElfHunt_JWT. This cookie looks something like this: From the objective hints and the name of the cookie we can safely assume that this is a JSON Web Token (JWT) and looking at the source code for main.js we can see that the JWT is being split into three parts with the ‘.’ Acting as a delimiter. The inline comments conveniently let us know that the

```javascript
function parseJwtPayload(token) {
  // Split the JWT into its three parts
  const parts = token.split('.');
  // The payload is the second part. We decode it from base64 and parse the JSON
  try {
```

**Expected:** eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJzcGVlZCI6LTUwMH0.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2023`
- Path: `OBJECTIVE 16 - Elf Hunt .md`
- Commit: `ca1bcfe001b310f6186a0b959ae05824e829dd6e`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2016%20-%20Elf%20Hunt%20.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
