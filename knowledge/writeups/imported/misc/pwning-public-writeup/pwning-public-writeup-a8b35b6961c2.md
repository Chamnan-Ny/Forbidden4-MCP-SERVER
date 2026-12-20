# misc190 recon2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F056A1C23B1DBC5`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/misc190-recon2/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/misc190-recon2/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

Find the attackers full name. See attached file on Recon 1. The format of the flag is <REDACTED_FLAG>. It will be obvious when you've found the name.

## Concept

Find the attackers full name. See attached file on Recon 1. The format of the flag is <REDACTED_FLAG>. It will be obvious when you've found the name.

## Objective

Reproduce the documented solution for misc190 recon2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, whois

## Phases

### exploitation: Solution

Following on from Recon 1, we found our attacker's website at dynamiclock.pw. whois yields little, and the site itself seems to be run via CloudFlare. On the site, there's a contact form. We fill out the contact form and wait for an email from William. The message header shows the real IP address: Received: from www.dynamiclock.pw (dynamiclock.pw [{target_ip}]) by ismtpd0006p1iad1.sendgrid.net (SG) with ESMTP id KCN0Sh5tQh6zFMmjd1yiag Visit {target_ip} and we get a plain directory listing with

**Expected:** shows the real IP address: Received: from www.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/misc190-recon2/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/misc190-recon2/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
