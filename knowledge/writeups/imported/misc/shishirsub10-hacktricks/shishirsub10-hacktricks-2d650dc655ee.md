# 79 - Pentesting Finger

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-424980CCF62ABA1F`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-finger.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-finger.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The Finger program/service is utilized for retrieving details about computer users. Typically, the information provided includes the user's login name, full name, and, in some cases, additional details. These extra details could encompass the office location and phone number (if available), the time the user logged in, the period of inactivity (idle time), the last instance mail was read by the user, and the contents of the user's plan and project files. Default port: 79

## Concept

The Finger program/service is utilized for retrieving details about computer users. Typically, the information provided includes the user's login name, full name, and, in some cases, additional details. These extra details could encompass the office location and phone number (if available), the time the user logged in, the period of inactivity (idle time), the last instance mail was read by the user, and the contents of the user's plan and project files. Default port: 79

## Objective

Reproduce the documented solution for 79 - Pentesting Finger and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Info
- User enumeration
- User enumeration** (command 2)
- Finger Bounce

## Tools

nmap, netcat

## Phases

### analysis: **Basic Info**

The Finger program/service is utilized for retrieving details about computer users. Typically, the information provided includes the user's login name, full name, and, in some cases, additional details. These extra details could encompass the office location and phone number (if available), the time the user logged in, the period of inactivity (idle time), the last instance mail was read by the user, and the contents of the user's plan and project files. Default port: 79

**Expected:** PORT   STATE SERVICE
79/tcp open  finger

### enumeration: **User enumeration**

Alternatively you can use finger-user-enum from pentestmonkey, some examples:

```bash
finger @       #List users
finger admin@  #Get info of user
finger user@   #Get info of user
```

### enumeration: **User enumeration** (command 2)

Alternatively you can use finger-user-enum from pentestmonkey, some examples:

```bash
finger-user-enum.pl -U users.txt -t {target_ip}
finger-user-enum.pl -u root -t {target_ip}
finger-user-enum.pl -U users.txt -T ips.txt
```

### analysis: Finger Bounce

Use a system as a finger relay Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to

**Expected:** finger user@host@victim
finger @internal@external

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-finger.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-finger.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
