# SECCON CTF 2014: Choose the number

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E535C970FAC530A`
> Repository: ctfs/write-ups-2014
> Original path: seccon-ctf-2014/choose-the-number/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/choose-the-number/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Seccon CTF 2014
**Difficulty:** 

## Description

This service gives you a list of numbers, and then asks for either the lowest or the highest of those numbers. If you enter the correct answer, the next challenge appears. We wrote a Python script to automate this, and let it run for a while. After answering 100 challenges correctly, the flag is revealed: The flag is <REDACTED_FLAG>.

## Concept

This service gives you a list of numbers, and then asks for either the lowest or the highest of those numbers. If you enter the correct answer, the next challenge appears. We wrote a Python script to automate this, and let it run for a while. After answering 100 challenges correctly, the flag is revealed: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for SECCON CTF 2014: Choose the number and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

netcat, python

## Phases

### analysis: Write-up

This service gives you a list of numbers, and then asks for either the lowest or the highest of those numbers. If you enter the correct answer, the next challenge appears. We wrote a Python script to automate this, and let it run for a while. After answering 100 challenges correctly, the flag is revealed: The flag is <REDACTED_FLAG>.

```bash
nc number.quals.seccon.jp 31337
0, 7, -3
The maximum number? 7
6, 0, -3, -2
The maximum number? 6
-8, 3, 0, 6, 4
The minimum number? -8
2, 0, -8, 2, 5, 2
The maximum number?
```

**Expected:** revealed: The flag is <REDACTED_FLAG>.

### analysis: Write-up (command 2)

This service gives you a list of numbers, and then asks for either the lowest or the highest of those numbers. If you enter the correct answer, the next challenge appears. We wrote a Python script to automate this, and let it run for a while. After answering 100 challenges correctly, the flag is revealed: The flag is <REDACTED_FLAG>.

Documented artifact:
-4221710437, -1740702929, 4270517397, 3209397296, 3762024025, -3672989483, -775093555, 4151733183, 3564119176, -2899783113, -3331662677, 642770555, -3121798555, 1288976181, -3587672601, 2905985917, 2137540564, 1172635558, -1479609079, -1248372983, 3873677181, 1248052749, -1034576168, 2036474576, -253149619, -2392684096, -1930807573, -2317594216, 929234744, -1670667531, -1628006672, 879994792, 1969573571, -1305518363, -1355550455, 1095362934, -124373352, -1807675908, 3878897952, -1837056383, -2612347417, -1268914355, 4050965082, 1631467597, 2186132639, -2873319762, 2416444358, 3467519746, 1294589509, 690827023, -1648894301, 3245051371, -4125602438, 2445841557, -47857822, -148422805, 1594344784, -2702599035, -2113258438, 439412574, -3648358307, 701139315, 2674841307, -276835850, 2008480906, -742379070, -854097465, 2338492179, 653621662, 3204170814, -4292552234, -592497316, -2541019100, -1497564068, -1732032680, 188766876, -2759314033, 1756911371, -2155898580, 1151212441, -2647634085, 3941284198, -1621905813, 3066978392, 2108513714, -2592441740, -2432239477, 582366717, 151030349, -3056239567, -3323966535, 3134812599, -210623722

**Expected:** revealed: The flag is <REDACTED_FLAG>.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `seccon-ctf-2014/choose-the-number/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/choose-the-number/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
