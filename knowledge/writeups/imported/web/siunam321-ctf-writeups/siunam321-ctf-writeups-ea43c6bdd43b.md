# Chess

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3796781A14EF5224`
> Repository: siunam321/CTF-Writeups
> Original path: GuidePoint-Security-Oct27-2022/Web/Chess/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/GuidePoint-Security-Oct27-2022/Web/Chess/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** GuidePoint Security Oct 27 2022
**Difficulty:** 

## Description

Overall difficulty for me: Easy In this challenge, we can spawn a docker instance:

## Concept

Overall difficulty for me: Easy In this challenge, we can spawn a docker instance:

## Objective

Reproduce the documented solution for Chess and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

file, docker

## Phases

### flag_recovery: Find the flag

Home page: Let's see how this chess game works by viewing their JavaScript! Hmm... The StormCTF* variables look sussy. Note: I tried to deobfuscate that, but no luck. Let's take step back. In here, we can download a sample PGN file: How about we upload and load this file?? We got the flag!

Documented artifact:

**Expected:** ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/Chess]
└─# cat /home/nam/Downloads/sample.pgn 
[Event "ICS Unrated Chess Match"]
[Site "?"]
[Date "2010.07.18"]
[Round "?"]
[White "GuestSXJG"]
[Black "GuestRBZS"]
[TimeControl "300+0"]
[Result "1-0"]

1. e4 e6 2. d4 g6 3. d5 Bg7 4. dxe6 fxe6 5. Nf3 Ne7 6. Bg5 c6 7. e5 Qa5+ 
8. Qd2 Qb6 9. Bxe7 Kxe7 10. Qg5+ Ke8 11. b3 Rf8 12. Bd3 d6 13. c3 dxe5 
14. Nxe5 Qxf2+ 15. Kd1 Bxe5 16. Qxe5 Qxg2 17. Be4 Rf1+ 18. Rxf1 Qxf1+ 19. Kc2 
Nd7 20. Qh8+ Qf8 21. Qxh7 Ne5 22. Nd2 Bd7 23. Nc4 Qf2+ 24. Nd2 Rd8 25. Rf1 
Qe3 26. Bxg6+ Nxg6 27. Qf7# 
{GuestRBZS checkmated} 1-0

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `GuidePoint-Security-Oct27-2022/Web/Chess/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/GuidePoint-Security-Oct27-2022/Web/Chess/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
