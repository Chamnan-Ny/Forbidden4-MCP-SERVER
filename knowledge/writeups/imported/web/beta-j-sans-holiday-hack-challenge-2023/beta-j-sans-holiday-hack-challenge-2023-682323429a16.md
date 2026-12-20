# OBJECTIVE 18 - The Captain's Comms

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A084F7B59C8120AF`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2023
> Original path: OBJECTIVE 18 - The Captain's Comms .md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2018%20-%20The%20Captain's%20Comms%20.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** SANS Holiday Hack Challenge 2023
**Difficulty:** 

## Description

_Completed by 2.61% of challenge participants_

## Concept

_Completed by 2.61% of challenge participants_

## Objective

_Completed by 2.61% of challenge participants_

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Tools

burpsuite, curl, file

## Phases

### analysis: PROCEDURE :

By intercepting in BURP we can see the value of a Bearer token in an authorization header: Authorizaion: Bearer eyJhbG..... From the Just Watch This: Owner’s Card we also learn that the radioMonitor role token is stored in /jwtDefault/rMonitor.tok which we can retrieve using curl and the bearer token we just got: By pasting the output to jwt.io (or performing a base64 decode) we can see that the JWT we obtained contains the following: This confirms that we now have the JWT token required for the

```bash
curl https://captainscomms.com/jwtDefault/rMonitor.tok -H "Authorization: Bearer eyJhb..."
```

**Expected:** output to jwt.

### analysis: PROCEDURE : (command 2)

By intercepting in BURP we can see the value of a Bearer token in an authorization header: Authorizaion: Bearer eyJhbG..... From the Just Watch This: Owner’s Card we also learn that the radioMonitor role token is stored in /jwtDefault/rMonitor.tok which we can retrieve using curl and the bearer token we just got: By pasting the output to jwt.io (or performing a base64 decode) we can see that the JWT we obtained contains the following: This confirms that we now have the JWT token required for the

Documented artifact:
{
  "alg": "RS256",
  "typ": "JWT"
}
{
  "iss": "HHC 2023 Captain's Comms",
  "iat": 1699485795.3403327,
  "exp": 1809937395.3403327,
  "aud": "Holiday Hack 2023",
  "role": "radioMonitor"
}

**Expected:** output to jwt.

### analysis: PROCEDURE : (command 3)

By intercepting in BURP we can see the value of a Bearer token in an authorization header: Authorizaion: Bearer eyJhbG..... From the Just Watch This: Owner’s Card we also learn that the radioMonitor role token is stored in /jwtDefault/rMonitor.tok which we can retrieve using curl and the bearer token we just got: By pasting the output to jwt.io (or performing a base64 decode) we can see that the JWT we obtained contains the following: This confirms that we now have the JWT token required for the

```bash
curl https://captainscomms.com/jwtDefault/rDecoder.tok -H "Authorization: Bearer eyJhb..”
```

**Expected:** output to jwt.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2023`
- Path: `OBJECTIVE 18 - The Captain's Comms .md`
- Commit: `ca1bcfe001b310f6186a0b959ae05824e829dd6e`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2018%20-%20The%20Captain's%20Comms%20.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
