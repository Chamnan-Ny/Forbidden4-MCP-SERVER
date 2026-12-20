# misc140 recon1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-66B5A305BF939958`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/misc140-recon1/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/misc140-recon1/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

Someone has attacked your site. We have attached a log collected from the time of the attack. This task is split into two parts. The end goal (Recon 2) is to find the full name of the attacker. The flag for Recon 1 is *not* the name of the attacker. Recon 1 flag will appear as 9447{...} on your screen when you find it.

## Concept

Someone has attacked your site. We have attached a log collected from the time of the attack. This task is split into two parts. The end goal (Recon 2) is to find the full name of the attacker. The flag for Recon 1 is *not* the name of the attacker. Recon 1 flag will appear as 9447{...} on your screen when you find it.

## Objective

Reproduce the documented solution for misc140 recon1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, dig

## Phases

### exploitation: Solution

In the provided log file, we can see that the address {target_ip} has repeatedly accessed /admin, getting 403s until the last entry, where it gets a 200 response. This is probably the IP that attacked us. dig -x {target_ip} yields the name www.williestoleyour.pw. Going to that site yields a fairly generic looking site which promises to offer penetration testing. Clearly, "willie" stole our passwords. There's not much of interest on www.williestoleyour.pw itself. However, using the Internet

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/misc140-recon1/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/misc140-recon1/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
