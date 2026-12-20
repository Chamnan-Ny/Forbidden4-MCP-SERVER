# 1026 - Pentesting Rusersd

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9D978D2B256FE306`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/1026-pentesting-rusersd.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/1026-pentesting-rusersd.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This protocol will provide you the usernames of the host. You may be able to find this services listed by the port-mapper service like this:

## Concept

This protocol will provide you the usernames of the host. You may be able to find this services listed by the port-mapper service like this:

## Objective

Reproduce the documented solution for 1026 - Pentesting Rusersd and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Phases

### enumeration: Enumeration

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks C

Documented artifact:
root@kali:~# apt-get install rusers
root@kali:~# rusers -l {target_ip}
Sending broadcast for rusersd protocol version 3...
Sending broadcast for rusersd protocol version 2...
tiff       potatohead:console         Sep  2 13:03   22:03
katykat    potatohead:ttyp5           Sep  1 09:35      14

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/1026-pentesting-rusersd.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/1026-pentesting-rusersd.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
