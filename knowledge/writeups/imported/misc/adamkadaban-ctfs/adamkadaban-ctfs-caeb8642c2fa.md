# Enumeration

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-040B86603A0FB3FD`
> Repository: Adamkadaban/CTFs
> Original path: 2.Labs/CTFChallenge/2.VulnLawyers/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/2.Labs/CTFChallenge/2.VulnLawyers/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTFs
**Difficulty:** 

## Description

Note: I have placed by ctfchallenge cookie string in an environment variable called ctfc

## Concept

Note: I have placed by ctfchallenge cookie string in an environment variable called ctfc

## Objective

Reproduce the documented solution for Enumeration and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- root directory
- subfinder

## Tools

gobuster, subfinder

## Phases

### analysis: root directory

gobuster dir -u http://www.vulnlawyers.co.uk/ -w /usr/share/wordlists/ctf/content.txt -t 1 -c $ctfc --delay .1s

**Expected:** ===============================================================
Gobuster v3.3
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                     http://www.vulnlawyers.co.uk/
[+] Method:                  GET
[+] Threads:                 1
[+] Delay:                   100ms
[+] Wordlist:                /usr/share/wordlists/ctf/content.txt
[+] Negative Status codes:   404
[+] Cookies:                 $ctfc
[+] User Agent:              gobuster/3.3
[+] Timeout:                 10s
===============================================================
2022/12/19 07:01:52 Starting gobuster in directory enumeration mode
===============================================================
/css                  (Status: 301) [Size: 178] [--> http://www.vulnlawyers.co.uk/css/]
/denied               (Status: 401) [Size: 1020]
/images               (Status: 301) [Size: 178] [--> http://www.vulnlawyers.co.uk/images/]
/js

### analysis: subfinder

subfinder -d vulnlawyers.co.uk api.vulnbegin.co.uk appears to show the same thing as the data subdomain

**Expected:** [INF] Loading provider config from '/root/.config/subfinder/provider-config.yaml'
[INF] Enumerating subdomains for 'vulnlawyers.co.uk'
www.vulnlawyers.co.uk
data.vulnlawyers.co.uk
api.vulnlawyers.co.uk
vulnlawyers.co.uk
[INF] Found 4 subdomains for 'vulnlawyers.co.uk' in 13 seconds 907 milliseconds

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `2.Labs/CTFChallenge/2.VulnLawyers/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/2.Labs/CTFChallenge/2.VulnLawyers/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
