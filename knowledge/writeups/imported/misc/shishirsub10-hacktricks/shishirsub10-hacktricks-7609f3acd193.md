# 548 - Pentesting Apple Filing Protocol (AFP)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B1F3C8BC2E82035`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/584-pentesting-afp.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/584-pentesting-afp.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The Apple Filing Protocol (AFP), once known as AppleTalk Filing Protocol, is a specialized network protocol included within the Apple File Service (AFS). It is designed to provide file services for macOS and the classic Mac OS. AFP stands out for supporting Unicode file names, POSIX and access control list permissions, resource forks, named extended attributes, and sophisticated file locking mechanisms. It was the main protocol for file services in Mac OS 9 and earlier versions. Default Port: 548

## Concept

The Apple Filing Protocol (AFP), once known as AppleTalk Filing Protocol, is a specialized network protocol included within the Apple File Service (AFS). It is designed to provide file services for macOS and the classic Mac OS. AFP stands out for supporting Unicode file names, POSIX and access control list permissions, resource forks, named extended attributes, and sophisticated file locking mechanisms. It was the main protocol for file services in Mac OS 9 and earlier versions. Default Port: 548

## Objective

Reproduce the documented solution for 548 - Pentesting Apple Filing Protocol (AFP) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Enumeration

## Tools

nmap, file

## Phases

### analysis: Basic Information

The Apple Filing Protocol (AFP), once known as AppleTalk Filing Protocol, is a specialized network protocol included within the Apple File Service (AFS). It is designed to provide file services for macOS and the classic Mac OS. AFP stands out for supporting Unicode file names, POSIX and access control list permissions, resource forks, named extended attributes, and sophisticated file locking mechanisms. It was the main protocol for file services in Mac OS 9 and earlier versions. Default Port: 54

**Expected:** PORT    STATE SERVICE
548/tcp open  afp

### enumeration: **Enumeration**

For the enumeration of AFP services, the following commands and scripts are useful: Scripts and Their Descriptions: afp-ls: This script is utilized to list the available AFP volumes and files. afp-path-vuln: It lists all AFP volumes and files, highlighting potential vulnerabilities. afp-serverinfo: This provides detailed information about the AFP server. afp-showmount: It lists available AFP shares along with their respective ACLs.

```bash
msf> use auxiliary/scanner/afp/afp_server_info
nmap -sV --script "afp-* and not dos and not brute" -p
```

**Expected:** showmount: It lists available AFP shares along with their respective ACLs.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/584-pentesting-afp.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/584-pentesting-afp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
