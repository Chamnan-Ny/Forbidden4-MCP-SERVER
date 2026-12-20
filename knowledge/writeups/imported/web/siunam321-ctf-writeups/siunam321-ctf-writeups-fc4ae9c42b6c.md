# Authentication bypass via information disclosure

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CCC57640684C855A`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Information-Disclosure/ID-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Information-Disclosure/ID-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Authentication bypass via information disclosure! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Authentication bypass via information disclosure! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Authentication bypass via information disclosure and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

gobuster, dirb, burpsuite

## Phases

### exploitation: Exploitation

Home page: Login as user wiener: After using gobuster, we can see the admin panel is in /admin: However, when I reach there: Hmm... It only allows local users, which is using the localhost(127.0.0.1) IP address. But, when I change the method from GET to TRACE, something interesting happend: It has a custom HTTP header called X-Custom-IP-Authorization, which contain my IP address! Now, what if I also include that custom header in my request? I'm authenticated!! In Burp Suite, we can add that cust

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Information-Disclosure/ID-4]
└─# gobuster dir -u https://0aaf009f04cd8875c0660ff5003900a4.web-security-academy.net/ -w /usr/share/wordlists/dirb/common.txt
[...]
/Admin                (Status: 401) [Size: 2348]
/ADMIN                (Status: 401) [Size: 2348]
/admin                (Status: 401) [Size: 2348]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Information-Disclosure/ID-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Information-Disclosure/ID-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
