---
id: challenge-chess-85952c
name: Chess
description: Overall difficulty for me: Easy In this challenge, we can spawn a docker instance:
category: web
triggers: [chess, general, guidepoint security oct 27 2022]
tools: [file, docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-ea43c6bdd43b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Chess

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-ea43c6bdd43b.json` (`TECH-3796781A14EF5224`)
**Source validation:** `imported`

## When to use

- Chess
- general
- GuidePoint Security Oct 27 2022

## Steps

### 1. Find the flag

Home page: Let's see how this chess game works by viewing their JavaScript! Hmm... The StormCTF* variables look sussy. Note: I tried to deobfuscate that, but no luck. Let's take step back. In here, we can download a sample PGN file: How about we upload and load this file?? We got the flag! Documented artifact:

**Expected:** ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/Chess] └─# cat /home/nam/Downloads/sample.pgn [Event "ICS Unrated Chess Match"] [Site "?"] [Date "2010.07.18"] [Round "?"] [White "GuestSXJG"] [Black "GuestRBZS"] [TimeControl "300+0"] [Result "1-0"] 1. e4 e6 2. d4 g6 3. d5 Bg7 4. dxe6 fxe6 5. Nf3 Ne7 6. Bg5 c6 7. e5 Qa5+ 8. Qd2 Qb6 9. Bxe7 Kxe7 10. Qg5+ Ke8 11. b3 Rf8 12. Bd3 d6 13. c3 dxe5 14. Nxe5 Qxf2+ 15. Kd1 Bxe5 16. Qxe5 Qxg2 17. Be4 Rf1+ 18. Rxf1 Qxf1+ 19. Kc2 Nd7 20. Qh8+ Qf8 21

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
