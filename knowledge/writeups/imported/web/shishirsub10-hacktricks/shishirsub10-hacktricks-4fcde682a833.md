# 1723 - Pentesting PPTP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AABF812D835353FD`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/1723-pentesting-pptp.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/1723-pentesting-pptp.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

WhiteIntel is a dark-web fueled search engine that offers free functionalities to check if a company or its customers have been compromised by stealer malwares. Their primary goal of WhiteIntel is to combat account takeovers and ransomware attacks resulting from information-stealing malware. You can check their website and try their engine for free at: {% embed url="https://whiteintel.io" %}

## Concept

WhiteIntel is a dark-web fueled search engine that offers free functionalities to check if a company or its customers have been compromised by stealer malwares. Their primary goal of WhiteIntel is to combat account takeovers and ransomware attacks resulting from information-stealing malware. You can check their website and try their engine for free at: {% embed url="https://whiteintel.io" %}

## Objective

Reproduce the documented solution for 1723 - Pentesting PPTP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

nmap

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
nmap –Pn -sSV -p1723
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/1723-pentesting-pptp.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/1723-pentesting-pptp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
