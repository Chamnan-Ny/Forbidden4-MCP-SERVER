# Protocol Information

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F5253E12DCA6B15`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/10000-network-data-management-protocol-ndmp.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/10000-network-data-management-protocol-ndmp.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Objective

Reproduce the documented solution for Protocol Information and recover the flag.

## Prerequisites

- Install: pip3 install cpppo

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

nmap, python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT      STATE SERVICE REASON  VERSION
10000/tcp open  ndmp    syn-ack Symantec/Veritas Backup Exec ndmp

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
nmap -n -sV --script "ndmp-fs-info or ndmp-version" -p 10000  #Both are default scripts
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
msf5 > use exploit/unix/misc/distcc_exec
nmap -p 3632  --script distcc-cve2004-2687 --script-args="distcc-exec.cmd='id'"
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
nmap -n -sV --script enip-info -p 44818 
pip3 install cpppo
python3 -m cpppo.server.enip.list_services [--udp] [--broadcast] --list-identity -a
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/10000-network-data-management-protocol-ndmp.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/10000-network-data-management-protocol-ndmp.md
- Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/3632-pentesting-distcc.md
- Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/44818-ethernetip.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
