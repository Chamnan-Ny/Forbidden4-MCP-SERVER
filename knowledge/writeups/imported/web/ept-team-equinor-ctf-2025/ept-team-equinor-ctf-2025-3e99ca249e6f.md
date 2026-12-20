# Hackermon Writeup - Team B00S

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3642B9E8C64DA4C3`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/web/Hackermon/B00S/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/Hackermon/B00S/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

When choosing an attack the browser sends a POST packet, containing a JWT. If we decode this JWT in BurpSuite we can see some interesting information: JWT: A JWT is created by three things, the header, the payload and finally a signature, each being separated by 2 periods. By looking at this JWT, we see that there is no signature at all which we know because there is no content after the second period. We can also see this based on the information in the header of the JWT. JWT Header (decode Base64): JWT Payload (decode Base64): In the payload of the JWT, we can see some information about the current game we are playing after we have sent a packet for our attack. For instance we see our HP,

## Concept

When choosing an attack the browser sends a POST packet, containing a JWT. If we decode this JWT in BurpSuite we can see some interesting information: JWT: A JWT is created by three things, the header, the payload and finally a signature, each being separated by 2 periods. By looking at this JWT, we see that there is no signature at all which we know because there is no content after the second period. We can also see this based on the information in the header of the JWT. JWT Header (decode Base64): JWT Payload (decode Base64): In the payload of the JWT, we can see some information about the current game we are playing after we have sent a packet for our attack. For instance we see our HP,

## Objective

Reproduce the documented solution for Hackermon Writeup - Team B00S and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Exploit
- The Exploit (command 2)

## Tools

burpsuite

## Phases

### exploitation: The Exploit

When choosing an attack the browser sends a POST packet, containing a JWT. If we decode this JWT in BurpSuite we can see some interesting information: JWT: A JWT is created by three things, the header, the payload and finally a signature, each being separated by 2 periods. By looking at this JWT, we see that there is no signature at all which we know because there is no content after the second period. We can also see this based on the information in the header of the JWT. JWT Header (decode Bas

Documented artifact:
"eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJocFBsYXllciI6MTAwLCJocEVuZW15IjoxMDAsInJvdW5kIjowLCJwbGF5ZXJEYW1hZ2UiOjAsImVuZW15RGFtYWdlIjowLCJzdGFydGVkIjoxNzYzMzI4OTc0MTY5LCJpYXQiOjE3NjMzMjg5NzQsImV4cCI6MTc2MzMzMjU3NH0."

**Expected:** {"alg":"none", "typ":"JWT"}

### exploitation: The Exploit (command 2)

When choosing an attack the browser sends a POST packet, containing a JWT. If we decode this JWT in BurpSuite we can see some interesting information: JWT: A JWT is created by three things, the header, the payload and finally a signature, each being separated by 2 periods. By looking at this JWT, we see that there is no signature at all which we know because there is no content after the second period. We can also see this based on the information in the header of the JWT. JWT Header (decode Bas

Documented artifact:
{
 "hpPlayer":100,
 "hpEnemy":100,
 "round":0,
 "playerDamage":0,
 "enemyDamage":0,
 "started":1763328974169,
 "iat":1763328974,
 "exp":1763332574
}

**Expected:** {"alg":"none", "typ":"JWT"}

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/web/Hackermon/B00S/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/Hackermon/B00S/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
