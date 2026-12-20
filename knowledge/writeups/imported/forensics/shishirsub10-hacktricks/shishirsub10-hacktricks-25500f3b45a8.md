# 49 - Pentesting TACACS+

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11E86A8DB12904B7`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/49-pentesting-tacacs+.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/49-pentesting-tacacs+.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

The Terminal Access Controller Access Control System (TACACS) protocol is used to centrally validate users trying to access routers or Network Access Servers (NAS). Its upgraded version, TACACS+, separates the services into authentication, authorization, and accounting (AAA). Default port: 49

## Concept

The Terminal Access Controller Access Control System (TACACS) protocol is used to centrally validate users trying to access routers or Network Access Servers (NAS). Its upgraded version, TACACS+, separates the services into authentication, authorization, and accounting (AAA). Default port: 49

## Objective

Reproduce the documented solution for 49 - Pentesting TACACS+ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Brute-forcing the Key

## Tools

wireshark

## Phases

### analysis: Basic Information

The Terminal Access Controller Access Control System (TACACS) protocol is used to centrally validate users trying to access routers or Network Access Servers (NAS). Its upgraded version, TACACS+, separates the services into authentication, authorization, and accounting (AAA). Default port: 49

**Expected:** PORT   STATE  SERVICE
49/tcp open   tacacs

### analysis: Brute-forcing the Key

Loki can be used to brute force the key: If the key is successfully bruteforced (usually in MD5 encrypted format), we can access the equipment and decrypt the TACACS-encrypted traffic.

**Expected:** sudo loki_gtk.py

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/49-pentesting-tacacs+.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/49-pentesting-tacacs+.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
