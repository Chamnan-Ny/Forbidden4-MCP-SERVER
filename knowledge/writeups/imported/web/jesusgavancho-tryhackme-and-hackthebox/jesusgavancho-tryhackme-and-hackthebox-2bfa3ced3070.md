# Intro to Offensive Security

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E70A53780E89B5C`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Intro to Offensive Security.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20to%20Offensive%20Security.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Hack your first website (legally in a safe environment) and experience an ethical hacker's job.

## Concept

Hack your first website (legally in a safe environment) and experience an ethical hacker's job.

## Objective

Reproduce the documented solution for Intro to Offensive Security and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hacking your first machine

## Tools

gobuster

## Phases

### analysis: Hacking your first machine

Start Machine ﻿﻿﻿Before going into cyber security careers and what offensive security is, let's get you hacking (and yes, its legal, all exercises are fake simulations) Your first hack Click the "Start Machine" button. Once loaded in Split View in your browser, you will have access to a machine you'll use to hack a fake bank application called FakeBank. If you don't see the machine appear, use the blue Show Split View button on the top-right of this page. We will use a command-line application c

**Expected:** ubuntu@tryhackme:~/Desktop$ gobuster -u http://fakebank.com -w wordlist.txt dir  =====================================================
Gobuster v2.0.1
=====================================================
[+] Mode         : dir
[+] Url/Domain   : http://fakebank.com/
[+] Threads      : 10
[+] Wordlist     : wordlist.txt
[+] Status codes : 200,204,301,302,307,403
[+] Timeout      : 10s
=====================================================
2022/04/11 18:23:28 Starting gobuster
=====================================================
/images (Status: 301)
/DIRECTORY_NAME_OUTPUT (Status: 200)
=====================================================
2022/04/11 18:23:38 Finished
=====================================================
...
ubuntu@tryhackme:~/Desktop$ ls
FakeBank.desktop  mate-terminal.desktop  wordlist.txt
ubuntu@tryhackme:~/Desktop$ gobuster -u http://fakebank.com/ -w wordlist.txt dir

=====================================================
Gobuster v2.0.1              OJ Reeves (@TheColonial)
=====================================================
[+] Mode         : dir
[+] Url/Domain   : http://fakebank.com/
[+] Threads      : 10
[+] Wordlist     : wordlist.txt
[+] Status codes : 2

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Intro to Offensive Security.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20to%20Offensive%20Security.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
