# Blog

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D85F62F44FB223AA`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Blog.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Blog.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Billy Joel made a blog on his home computer and has started working on it. It's going to be so awesome! Enumerate this box and find the 2 flags that are hiding on it! Billy has some weird things going on his laptop. Can you maneuver around and get what you need? Or will you fall down the rabbit hole... In order to get the blog to work with AWS, you'll need to add blog.thm to your /etc/hosts file. Credit to Sq00ky for the root privesc idea ;) root.txt <REDACTED_HASH>* user.txt <REDACTED_HASH>* Where was user.txt found? Not where you think! /media/usb* What CMS was Billy using? wordpress* What version of the above CMS was being used? 5.0*

## Concept

Billy Joel made a blog on his home computer and has started working on it. It's going to be so awesome! Enumerate this box and find the 2 flags that are hiding on it! Billy has some weird things going on his laptop. Can you maneuver around and get what you need? Or will you fall down the rabbit hole... In order to get the blog to work with AWS, you'll need to add blog.thm to your /etc/hosts file. Credit to Sq00ky for the root privesc idea ;) root.txt <REDACTED_HASH>* user.txt <REDACTED_HASH>* Where was user.txt found? Not where you think! /media/usb* What CMS was Billy using? wordpress* What version of the above CMS was being used? 5.0*

## Objective

Reproduce the documented solution for Blog and recover the flag.

## Prerequisites

- Install: sudo apt install zbar-tools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

nmap, wget, file, steghide, ltrace, smbclient

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ┌──(root㉿kali)-[/home/kali]
└─# echo '{target_ip} blog.thm' >> /etc/hosts

┌──(kali㉿kali)-[~]
└─$ wpscan --url http://blog.thm --enumerate u 
_______________________________________________________________
         __          _______   _____
         \ \        / /  __ \ / ____|
          \ \  /\  / /| |__) | (___   ___  __ _ _ __ ®
           \ \/  \/ / |  ___/ \___ \ / __|/ _` | '_ \
            \  /\  /  | |     ____) | (__| (_| | | | |
             \/  \/   |_|    |_____/ \___|\__,_|_| |_|

         WordPress Security Scanner by the WPScan Team
                         Version 3.8.22
       Sponsored by Automattic - https://automattic.com/
       @_WPScan_, @ethicalhack3r, @erwan_lr, @firefart
_______________________________________________________________

[+] URL: http://blog.thm/ [{target_ip}]
[+] Started: Mon Oct  3 20:41:16 2022

Interesting Finding(s):

[+] Headers
 | Interesting Entry: Server: Apache/2.4.29 (Ubuntu)
 | Found By: Headers (Passive Detection)
 | Confidence: 100%

[+] robots.txt found: http://blog.thm/robots.txt
 | Interesting Entries:
 |  - /wp-admin/
 |  - /wp-admin/admin-ajax.php
 | Found By: Robots Txt (Aggressive Detection)
 | Confidence: 100%

[+

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
view-source:http://blog.thm/

powered-by-wordpress

content="WordPress 5.0"

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Blog.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Blog.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
