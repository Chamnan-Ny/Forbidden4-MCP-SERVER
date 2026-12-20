# 513 - Pentesting Rlogin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0859A3859BA2A7C6`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-rlogin.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-rlogin.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

In the past, rlogin was widely utilized for remote administration tasks. However, due to concerns regarding its security, it has largely been superseded by slogin and ssh. These newer methods provide enhanced security for remote connections. Default port: 513

## Concept

In the past, rlogin was widely utilized for remote administration tasks. However, due to concerns regarding its security, it has largely been superseded by slogin and ssh. These newer methods provide enhanced security for remote connections. Default port: 513

## Objective

Reproduce the documented solution for 513 - Pentesting Rlogin and recover the flag.

## Prerequisites

- Install: apt-get install rsh-client

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Login
- Login** (command 2)
- Find files

## Phases

### analysis: Basic Information

In the past, rlogin was widely utilized for remote administration tasks. However, due to concerns regarding its security, it has largely been superseded by slogin and ssh. These newer methods provide enhanced security for remote connections. Default port: 513

**Expected:** PORT    STATE SERVICE
513/tcp open  login

### analysis: **Login**

You can use the following command to try to login to a remote host where no password is required for access. Try using root is as username:

```bash
# Install client
apt-get install rsh-client
```

### analysis: **Login** (command 2)

You can use the following command to try to login to a remote host where no password is required for access. Try using root is as username:

```bash
rlogin  -l
```

### analysis: Find files

{% embed url="https://websec.nl/" %} Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting P

```bash
find / -name .rhosts
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-rlogin.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-rlogin.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
