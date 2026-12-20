# Authentication bypass via encryption oracle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8B95B2F8FE410F9`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-11/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-11/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Authentication bypass via encryption oracle! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Authentication bypass via encryption oracle! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for Authentication bypass via encryption oracle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite, cyberchef

## Phases

### exploitation: Exploitation

Home page: Login as user wiener: We also see that users can stay logged in: After logged in, a new cookie called stay-logged-in has been set. Hmm... Is there any way to decrypt that cookie value? After poking around the web site, I found something interesting: In all posts, users can leave comments. Let's take a look at the HTML form: As you can see, only the website field is not required. Let's try to leave some comments and intercept the request via Burp Suite's Repeater: When we send a valid

Documented artifact:

	
	
	Comment:
	
		Name:
		
		Email:
		
		Website:
		
	Post Comment

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-11]
└─# echo -n "Invalid email address: " | wc -m
23
...
AAAAAAAAAadministrator:1671605400893

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-11/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-11/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
