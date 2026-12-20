# Undiscovered

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9CB70BC8E1B7DD23`
> Repository: munazzir/Tryhackme-Writeup
> Original path: Undiscovered.md
> Source: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Undiscovered.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Write-up for Tryhackme room Undiscovered. Difficulty Level - Medium Start with nmap scan as usual. after that i tried directory brute-force with gobuster but no luck, since we add the domain name to our "/etc/hosts" maybe its something to do with sub-domains. using "wfuzz" we can brute-force subdomain now we need to add those sub domain to "/etc/hosts" to access. when we go to manager.undiscovered.thm we can see CMS type and version, with those details we can search for exploit available in Exploit Database i found these 2 vulnerable exploits. 1. RiteCMS 2.2.1 - Remote Code Execution (Authenticated) 2. RiteCMS 2.2.1 - Authenticated Remote Code Execution according to exploit database if we able to access "http://website/CMS" we can find login panel with luck using default credential we can login. so to do that i wrote bash script, we found the correct URL but unfortunately default passwor

## Concept

Write-up for Tryhackme room Undiscovered. Difficulty Level - Medium Start with nmap scan as usual. after that i tried directory brute-force with gobuster but no luck, since we add the domain name to our "/etc/hosts" maybe its something to do with sub-domains. using "wfuzz" we can brute-force subdomain now we need to add those sub domain to "/etc/hosts" to access. when we go to manager.undiscovered.thm we can see CMS type and version, with those details we can search for exploit available in Exploit Database i found these 2 vulnerable exploits. 1. RiteCMS 2.2.1 - Remote Code Execution (Authenticated) 2. RiteCMS 2.2.1 - Authenticated Remote Code Execution according to exploit database if we able to access "http://website/CMS" we can find login panel with luck using default credential we can login. so to do that i wrote bash script, we found the correct URL but unfortunately default passwor

## Objective

Reproduce the documented solution for Undiscovered and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Privilege Escalation

## Tools

nmap, gobuster, curl, file, hydra

## Phases

### privilege_escalation: Privilege Escalation

again run the linpeas get more details as user leonard "vim.basic" look suspicious so i went to checked the GTFOBINS, with suggested method we can escalate. Finally Root!! Hack the planet, spread the knowledge!!

```bash
/usr/bin/vim.basic -c ':py3 import os; os.setuid(0); os.execl("/bin/sh", "sh", "-c", "reset; exec sh")'
```

## Source

- Repository: `munazzir/Tryhackme-Writeup`
- Path: `Undiscovered.md`
- Commit: `f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e`
- URL: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Undiscovered.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
