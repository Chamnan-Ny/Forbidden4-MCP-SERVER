# Cyber Security Challenge 2016: Word of the rings

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46F20397A9B55288`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Reverse Engineering/Word-of-the-rings/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Reverse%20Engineering/Word-of-the-rings/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Reverse Engineering Points: 40 Challenge designer: Dieter Van Den Bosch Description: Dear Security Analyst, Many colleagues are alerting that their computer is acting weird, that their system seems to be controlled by someone else. Some are reporting they received an attachment via mail with an image of a face of a really strange old guy who looks like he really needs to go to the toilet. That’s all we know! Can you figure out the URL where the Remote Access ‘Trojan’ is downloaded? Then we can look in the logs who is infected and block the URL on the firewall and proxy. Thanks! Cheers, Your boss Hints: It's all about that base

## Concept

Category: Reverse Engineering Points: 40 Challenge designer: Dieter Van Den Bosch Description: Dear Security Analyst, Many colleagues are alerting that their computer is acting weird, that their system seems to be controlled by someone else. Some are reporting they received an attachment via mail with an image of a face of a really strange old guy who looks like he really needs to go to the toilet. That’s all we know! Can you figure out the URL where the Remote Access ‘Trojan’ is downloaded? Then we can look in the logs who is infected and block the URL on the firewall and proxy. Thanks! Cheers, Your boss Hints: It's all about that base

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: Word of the rings and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Getting hands on the code

## Tools

python, file, wireshark

## Phases

### analysis: Getting hands on the code

It seems that you have a MS Word file with BASE64 text. Or at least that what the ‘=’ signs in the end of the string indicate (as it is often used as padding in BASE64). When you decode the BASE64 string you get “YouShallNotPassword”. Which is already a hint that you need to enter that string as password somewhere. Let’s look at the VBA code of the Word-file (ALT+F11). When you want to look at the code it says you need a password, and by now you can guess what it is ;-). There are other ways to

```bash
python oledump.py -p plugin_http_heuristics.py  Word\ Of\ The\ Rings.doc
A: word/vbaProject.bin
 A1:       445 'PROJECT'
 A2:        41 'PROJECTwm'
 A3: M   15254 'VBA/ThisDocument'
               Plugin: HTTP Heuristics plugin
                 http://www.pleasedotheneedfull.ie/TeamViewer.zip
 A4:      3424 'VBA/_VBA_PROJECT'
 A5:      2934 'VBA/__SRP_0'
 A6:       217 'VBA/__SRP_1'
 A7:      4660 'VBA/__SRP_2'
 A8:       392 'VBA/__SRP_3'
 A9:       523 'VBA/dir'
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Reverse Engineering/Word-of-the-rings/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Reverse%20Engineering/Word-of-the-rings/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
