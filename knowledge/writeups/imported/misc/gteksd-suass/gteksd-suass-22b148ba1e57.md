# API Authentication Attacks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B04C7124D6423C6E`
> Repository: GTekSD/SUASS
> Original path: API Security/API Authentication Attacks.md
> Source: https://github.com/GTekSD/SUASS/blob/3b34d746d7d4b257c1a040763e0c6d3611decd3d/API%20Security/API%20Authentication%20Attacks.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Classic Authentication Attacks Basicly brute forcing accounts with burpsuite or WFUZZ to get account token (Bearer) This might be different between application that you are testing... Best solution is burpsuite pro API Token Attacks Token Forgerie Token predictability is one of the most easy attack vector used by hacker. It allow attacker to create a token forgerie attack steps Start burpSuite and go on the login page where the token auth is generated (it is possible to send the request from postman and intercept it on burpsuite also) Authentify and capture the token request (Manualy or via postman) Send the request to sequencer in burpsuite for a live capture request Create the slection and launch the attack If the tokens are similar, you can brute force some of the tokens to find valids one JWT Attacks JWT tokens are base64 encoded. This then allow for us the possibility to decode them

## Concept

Classic Authentication Attacks Basicly brute forcing accounts with burpsuite or WFUZZ to get account token (Bearer) This might be different between application that you are testing... Best solution is burpsuite pro API Token Attacks Token Forgerie Token predictability is one of the most easy attack vector used by hacker. It allow attacker to create a token forgerie attack steps Start burpSuite and go on the login page where the token auth is generated (it is possible to send the request from postman and intercept it on burpsuite also) Authentify and capture the token request (Manualy or via postman) Send the request to sequencer in burpsuite for a live capture request Create the slection and launch the attack If the tokens are similar, you can brute force some of the tokens to find valids one JWT Attacks JWT tokens are base64 encoded. This then allow for us the possibility to decode them

## Objective

Reproduce the documented solution for API Authentication Attacks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

burpsuite, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Simply run reapeater mode

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
wfuzz -d '{"email":"email@email.com","password":"FUZZ"}' -H 'Content-Type: application/json' -z file,/PASSWORD.txt -u http://something.com/api/auth/login --hc (IGNORE STATUS (ex: 500))

## Source

- Repository: `GTekSD/SUASS`
- Path: `API Security/API Authentication Attacks.md`
- Commit: `3b34d746d7d4b257c1a040763e0c6d3611decd3d`
- URL: https://github.com/GTekSD/SUASS/blob/3b34d746d7d4b257c1a040763e0c6d3611decd3d/API%20Security/API%20Authentication%20Attacks.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
