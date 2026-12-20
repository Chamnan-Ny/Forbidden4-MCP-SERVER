# SKIDZ

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B4CC5706EDEC4CF8`
> Repository: sameerfakhoury/CTFWriteups
> Original path: NCSCCTFv4/SKIDZ.md
> Source: https://github.com/sameerfakhoury/CTFWriteups/blob/c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1/NCSCCTFv4/SKIDZ.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** NCSCCTFv 4
**Difficulty:** easy

## Description

They say that *“Skidz was born to address the gap between cutting-edge international standards and the current cybersecurity landscape. With a commitment to specialization and deep expertise, we believe that real-world experience is essential to mastering cybersecurity challenges and driving innovation”,* That was a great speech but what if we went deeper and built an OSINT profile on them? Let’s investigate their usernames, team members, motives, and more. Please connect to the underlying socket to begin answering the questions

## Concept

They say that *“Skidz was born to address the gap between cutting-edge international standards and the current cybersecurity landscape. With a commitment to specialization and deep expertise, we believe that real-world experience is essential to mastering cybersecurity challenges and driving innovation”,* That was a great speech but what if we went deeper and built an OSINT profile on them? Let’s investigate their usernames, team members, motives, and more. Please connect to the underlying socket to begin answering the questions

## Objective

Reproduce the documented solution for SKIDZ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge Solution
- Challenge Solution (command 2)
- Challenge Solution (command 3)

## Tools

netcat, docker, sherlock

## Phases

### exploitation: Challenge Solution

Upon connecting to the socket using netcat we can see the first question says *How many members were on the Skidz team when they participated in the 2022 "Hack The Boo" competition ? , note: There name may not be the same L0L!!,* based on that we will make a google dork as "Hack The Boo" "2022" "skidz” we will find nothing Editing the same google dork to be more generic"Hack The Boo" "2022" we can see that there is lot’s of link presented, but as a CTF player the place where you want to check te

```bash
(2/9) What was the original name of the group Skidz back when they were in university?
Answer: Sk1Ds
Correct!
```

**Expected:** ┌──(kali㉿kali)-[~/Desktop/SkidzDocker]
└─$ nc 127.0.0.1 7834
Connecting...

                  .

                   .
         /^\     .
    /\   "V"
   /__\   I      O  o
  //..\\  I     .
  \].`[/  I
  /l\/j\  (]    .  O
 /. ~~ ,\/I          .
 \\L__j^\/I       o
  \/--v}  I     o   .
  |    |  I   _________
  |    |  I c(`       ')o
  |    l  I   \.     ,/
_/j  L l\_!  _//^---^\\_    -skidz

[x] Welcome to the Skidz Maze - a challenge where your OSINT skills will be tested to uncover the hidden secrets...

(1/9) How many members were on the Skidz team when they participated in the 2022 "Hack The Boo" competition? Note: Their names may not be the same L0L!! 
Answer: 6
Correct!

### exploitation: Challenge Solution (command 2)

Upon connecting to the socket using netcat we can see the first question says *How many members were on the Skidz team when they participated in the 2022 "Hack The Boo" competition ? , note: There name may not be the same L0L!!,* based on that we will make a google dork as "Hack The Boo" "2022" "skidz” we will find nothing Editing the same google dork to be more generic"Hack The Boo" "2022" we can see that there is lot’s of link presented, but as a CTF player the place where you want to check te

```bash
(3/9) What CVE did WilDN00B mention on Dec 18, 2024?
Answer: CVE-2024-55968
Correct!
```

**Expected:** ┌──(kali㉿kali)-[~/Desktop/SkidzDocker]
└─$ nc 127.0.0.1 7834
Connecting...

                  .

                   .
         /^\     .
    /\   "V"
   /__\   I      O  o
  //..\\  I     .
  \].`[/  I
  /l\/j\  (]    .  O
 /. ~~ ,\/I          .
 \\L__j^\/I       o
  \/--v}  I     o   .
  |    |  I   _________
  |    |  I c(`       ')o
  |    l  I   \.     ,/
_/j  L l\_!  _//^---^\\_    -skidz

[x] Welcome to the Skidz Maze - a challenge where your OSINT skills will be tested to uncover the hidden secrets...

(1/9) How many members were on the Skidz team when they participated in the 2022 "Hack The Boo" competition? Note: Their names may not be the same L0L!! 
Answer: 6
Correct!

### exploitation: Challenge Solution (command 3)

Upon connecting to the socket using netcat we can see the first question says *How many members were on the Skidz team when they participated in the 2022 "Hack The Boo" competition ? , note: There name may not be the same L0L!!,* based on that we will make a google dork as "Hack The Boo" "2022" "skidz” we will find nothing Editing the same google dork to be more generic"Hack The Boo" "2022" we can see that there is lot’s of link presented, but as a CTF player the place where you want to check te

Documented artifact:
Username = your GitHub ID/handle
Display name = your personal/professional name shown to others

**Expected:** ┌──(kali㉿kali)-[~/Desktop/SkidzDocker]
└─$ nc 127.0.0.1 7834
Connecting...

                  .

                   .
         /^\     .
    /\   "V"
   /__\   I      O  o
  //..\\  I     .
  \].`[/  I
  /l\/j\  (]    .  O
 /. ~~ ,\/I          .
 \\L__j^\/I       o
  \/--v}  I     o   .
  |    |  I   _________
  |    |  I c(`       ')o
  |    l  I   \.     ,/
_/j  L l\_!  _//^---^\\_    -skidz

[x] Welcome to the Skidz Maze - a challenge where your OSINT skills will be tested to uncover the hidden secrets...

(1/9) How many members were on the Skidz team when they participated in the 2022 "Hack The Boo" competition? Note: Their names may not be the same L0L!! 
Answer: 6
Correct!

## Source

- Repository: `sameerfakhoury/CTFWriteups`
- Path: `NCSCCTFv4/SKIDZ.md`
- Commit: `c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1`
- URL: https://github.com/sameerfakhoury/CTFWriteups/blob/c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1/NCSCCTFv4/SKIDZ.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
