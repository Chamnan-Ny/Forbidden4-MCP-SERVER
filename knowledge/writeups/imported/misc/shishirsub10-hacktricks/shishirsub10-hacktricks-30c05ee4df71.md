# Basic Information

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5015DFACBFA82DDD`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/24007-24008-24009-49152-pentesting-glusterfs.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/24007-24008-24009-49152-pentesting-glusterfs.md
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

Reproduce the documented solution for Basic Information and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Tools

file

## Phases

### enumeration: Enumeration

To interact with this filesystem you need to install the GlusterFS client (sudo apt-get install glusterfs-cli). To list and mount the available volumes you can use: If you receive an error trying to mount the filesystem, you can check the logs in /var/log/glusterfs/ Errors mentioning certificates can be fixed by stealing the files (if you have access to the system): /etc/ssl/glusterfs.ca /etc/ssl/glusterfs.key /etc/ssl/glusterfs.ca.pem And storing them in your machine /etc/ssl or /usr/lib/ssl di

```bash
sudo gluster --remote-host={target_ip} volume list
# This will return the name of the volumes

sudo mount -t glusterfs {target_ip}:/ /mnt/
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/24007-24008-24009-49152-pentesting-glusterfs.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/24007-24008-24009-49152-pentesting-glusterfs.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
