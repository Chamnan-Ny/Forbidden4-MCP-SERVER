# sssshhhh

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EF50C3544B200F5`
> Repository: downunderctf/Challenges_2024_Public
> Original path: beginner/sssshhhh/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/beginner/sssshhhh/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Challenges 2024 Public
**Difficulty:** 

## Description

Pix's Writeup ============ I can't believe they would lock up Kookaburras x( Maybe they were sick of being laughed at... Interesting, holding cells and they want a password, lets be smarter hackers and not just brute force the connection. If we pop this server binary in something like cutter or Binary Ninja, we can go a peeking for anything interesting! Running through a list of quick interesting keywords like "connect", "password", "username" "authentication", "auth" etc. We will get a hit for a few of them given its an SSH server. However if we look inside the RunSSH function, and then further narrow down into the WithPasswordAuth we see that there is a check against the value: ManIReallyHateThoseDamnKookaburras! And given we've seen mention of this inside: WithPasswordAuthentication we could reasonably come to the conclusion this might be a potential password! Which if we are enterpri

## Concept

Pix's Writeup ============ I can't believe they would lock up Kookaburras x( Maybe they were sick of being laughed at... Interesting, holding cells and they want a password, lets be smarter hackers and not just brute force the connection. If we pop this server binary in something like cutter or Binary Ninja, we can go a peeking for anything interesting! Running through a list of quick interesting keywords like "connect", "password", "username" "authentication", "auth" etc. We will get a hit for a few of them given its an SSH server. However if we look inside the RunSSH function, and then further narrow down into the WithPasswordAuth we see that there is a check against the value: ManIReallyHateThoseDamnKookaburras! And given we've seen mention of this inside: WithPasswordAuthentication we could reasonably come to the conclusion this might be a potential password! Which if we are enterpri

## Objective

Reproduce the documented solution for sssshhhh and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
____  __.             __          ___.                               
|    |/ _|____   ____ |  | _______ \_ |__  __ _____________________   
|       |   )     )  |__/ /_/ | |  |   |  \/ /_/  >                    
 \___|_  / \____/|____/\____ | |__|___|  /\___  /                     
       \/                   \/         \//_____/                      
_________        .__  .__                                             
\_   ___ \  ____ |  | |  |   ______                                   
/    \  \/_/ __ \|  | |  |  /  ___/                                   
\     \___\  ___/|  |_|  |__\___ \                                    
 \______  /\___  >____/____/____  >

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Welcome, pix!
This is the Kookaburra holding cells.
    Contained: 11912 Kookaburras
    -> No valid command

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
if (((*piVar10 == 0x68546b636f6c6e55) &&
      (iVar4 = 0x6c654365, *(int32_t *)(piVar10 + 1) == 0x6c654365)) &&
      (*(int16_t *)((int64_t)piVar10 + 0xc) == 0x736c)) {
```

## Source

- Repository: `downunderctf/Challenges_2024_Public`
- Path: `beginner/sssshhhh/solve/WRITEUP.md`
- Commit: `f2797a33d8f5851508f37e854afceedf85eee8a3`
- URL: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/beginner/sssshhhh/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
