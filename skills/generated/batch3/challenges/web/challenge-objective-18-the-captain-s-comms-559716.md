---
id: challenge-objective-18-the-captain-s-comms-559716
name: OBJECTIVE 18 - The Captain's Comms
description: _Completed by 2.61% of challenge participants_
category: web
triggers: [objective 18 - the captain s comms, jwt, sans holiday hack challenge 2023, objective, captain, comms]
tools: [burpsuite, curl, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2023-682323429a16
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 18 - The Captain's Comms

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2023-682323429a16.json` (`TECH-A084F7B59C8120AF`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 18 - The Captain's Comms
- jwt
- SANS Holiday Hack Challenge 2023

## Steps

### 1. PROCEDURE :

By intercepting in BURP we can see the value of a Bearer token in an authorization header: Authorizaion: Bearer <REDACTED_TOKEN> From the Just Watch This: Owner’s Card we also learn that the radioMonitor role token is stored in /jwtDefault/rMonitor.tok which we can retrieve using curl and the bearer token we just got: By pasting the output to jwt.io (or performing a base64 decode) we can see that the JWT we obtained contains the following: This confirms that we now have the JWT token required for the

```bash
curl https://captainscomms.com/jwtDefault/rMonitor.tok -H "Authorization=<REDACTED_SECRET> eyJhb..."
```

**Expected:** output to jwt.

### 2. PROCEDURE : (command 2)

By intercepting in BURP we can see the value of a Bearer token in an authorization header: Authorizaion: Bearer <REDACTED_TOKEN> From the Just Watch This: Owner’s Card we also learn that the radioMonitor role token is stored in /jwtDefault/rMonitor.tok which we can retrieve using curl and the bearer token we just got: By pasting the output to jwt.io (or performing a base64 decode) we can see that the JWT we obtained contains the following: This confirms that we now have the JWT token required for the Documented artifact: { "alg": "RS256", "typ": "JWT" } { "iss": "HHC 2023 Captain's Comms", "iat": 1699485795.3403327, "exp": 1809937395.3403327, "aud": "Holiday Hack 2023", "role": "radioMonitor" }

**Expected:** output to jwt.

### 3. PROCEDURE : (command 3)

By intercepting in BURP we can see the value of a Bearer token in an authorization header: Authorizaion: Bearer <REDACTED_TOKEN> From the Just Watch This: Owner’s Card we also learn that the radioMonitor role token is stored in /jwtDefault/rMonitor.tok which we can retrieve using curl and the bearer token we just got: By pasting the output to jwt.io (or performing a base64 decode) we can see that the JWT we obtained contains the following: This confirms that we now have the JWT token required for the

```bash
curl https://captainscomms.com/jwtDefault/rDecoder.tok -H "Authorization=<REDACTED_SECRET> eyJhb..”
```

**Expected:** output to jwt.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
