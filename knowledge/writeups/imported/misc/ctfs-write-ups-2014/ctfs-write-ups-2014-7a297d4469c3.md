# D-CTF 2014: Misc 400 – Conquest of Gaul

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-665EE5029BDED402`
> Repository: ctfs/write-ups-2014
> Original path: d-ctf-2014/misc-400/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/misc-400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** D CTF 2014
**Difficulty:** 

## Description

This server kept going down (the exploit is a once-off), so we were eventually provided with a VirtualBox image. Since everyone had the image, there would be two ways of solving this.

## Concept

This server kept going down (the exploit is a once-off), so we were eventually provided with a VirtualBox image. Since everyone had the image, there would be two ways of solving this.

## Objective

Reproduce the documented solution for D-CTF 2014: Misc 400 – Conquest of Gaul and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Intended solution: connect to the FTP server
- Alternate solution
- Alternate alternate solution

## Tools

file

## Phases

### exploitation: Intended solution: connect to the FTP server

It turns out you can log in with username anonymous and password anonymous, and also that the FTP server software is Cesar FTP server 0.99g. That version has a buffer overflow vulnerability in the MKD command, and there is even a Metasploit module for it! Exploiting that vulnerability gets you access. There is a hidden file on the desktop named ThisIsit.txt, and inside that the string you deserve a very nice Caesar Salad!. We tried using the entire string as well as Caesar Salad! as a key, but e

### exploitation: Alternate solution

We have the machine VM! Just boot it into single user mode, reset the password for the FTP Windows user account, and look on the machine. We found the file called ThisIsIt.txt and it was done. This was not the intended way to solve the challenge.

### exploitation: Alternate alternate solution

Even easier, after they handed out the VM image: Simply mount the .vdi and have a look at the file directly.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `d-ctf-2014/misc-400/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/misc-400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
