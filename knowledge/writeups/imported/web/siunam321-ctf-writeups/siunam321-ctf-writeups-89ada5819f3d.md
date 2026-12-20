# NahamStore

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72C48A02F29CA940`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/NahamStore/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/NahamStore/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** TryHackMe
**Difficulty:** 

## Description

1. Jimmy Jones SSN: Note: To finish this question, you have to complete Task 9 - RCE question 2 first. Rustscan: We can use ffuf to fuzz tthe subdomain: Found subdomains: www, shop, marketing, stock Let's append those subdomains to /etc/hosts: www.nahamstore.thm and shop.nahamstore.thm redirects me to nahamstore.thm. stock.nahamstore.thm is a API endpoint: marketing.nahamstore.thm is a "Marketing Manager Campaigns": Enumerating hidden directories:* nahamstore.thm: robots.txt: Nothing in robots.txt After finishing Task 9 - RCE question 2... In the nahamstore-2020-dev subdomain, we can see it's a blank page: We can enumerate hidden directory via feroxbuster: Found /api/ and /api/customers directory. When we reach to /api/customers/, it shows the above error message, and it needs customer_id GET parameter. Let's supply it and see what will happend: Found Jimmy Jones's ssn!

## Concept

1. Jimmy Jones SSN: Note: To finish this question, you have to complete Task 9 - RCE question 2 first. Rustscan: We can use ffuf to fuzz tthe subdomain: Found subdomains: www, shop, marketing, stock Let's append those subdomains to /etc/hosts: www.nahamstore.thm and shop.nahamstore.thm redirects me to nahamstore.thm. stock.nahamstore.thm is a API endpoint: marketing.nahamstore.thm is a "Marketing Manager Campaigns": Enumerating hidden directories:* nahamstore.thm: robots.txt: Nothing in robots.txt After finishing Task 9 - RCE question 2... In the nahamstore-2020-dev subdomain, we can see it's a blank page: We can enumerate hidden directory via feroxbuster: Found /api/ and /api/customers directory. When we reach to /api/customers/, it shows the above error message, and it needs customer_id GET parameter. Let's supply it and see what will happend: Found Jimmy Jones's ssn!

## Objective

Reproduce the documented solution for NahamStore and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Background (command 2)

## Tools

gobuster, ffuf, feroxbuster, dirb, burpsuite, sqlmap, curl, netcat, python, file

## Phases

### analysis: Background

In this room you will learn the basics of bug bounty hunting and web application hacking Difficulty: Medium Overall difficulty for me: Hard Add nahamstore.thm domain to /etc/hosts:

Documented artifact:
To start the challenge you'll need to add an entry into your /etc/hosts or c:\windows\system32\drivers\etc\hosts file pointing to your deployed TryHackMe box.

For Example:

{target_ip}                  nahamstore.thm

When enumerating subdomains you should perform it against the nahamstore.com domain. When you find a subdomain you'll need to add an entry into your /etc/hosts or c:\windows\system32\drivers\etc\hosts file pointing towards your deployed TryHackMe box IP address and substitute .com for .thm . For example if you discover the subdomain whatever.nahamstore.com you would add the following entry:

{target_ip}          something.nahamstore.thm

You'll now be able to view http://something.nahamstore.thm in your browser.
The tasks can be performed in any order but we suggest starting with subdomain enumeration.

**Expected:** NahamStore has been created to test what you've learnt with NahamSec's "Intro to Bug Bounty Hunting and Web Application Hacking" Udemy Course. Deploy the machine and once you've got an IP address move onto the next step!

Udemy Course created by @NahamSec | Labs created By @adamtlangley

### analysis: Background (command 2)

In this room you will learn the basics of bug bounty hunting and web application hacking Difficulty: Medium Overall difficulty for me: Hard Add nahamstore.thm domain to /etc/hosts:

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf]
└─# export RHOSTS={target_ip}  

┌──(root🌸siunam)-[~/ctf/thm/ctf]
└─# echo "$RHOSTS nahamstore.thm" | tee -a /etc/host

**Expected:** NahamStore has been created to test what you've learnt with NahamSec's "Intro to Bug Bounty Hunting and Web Application Hacking" Udemy Course. Deploy the machine and once you've got an IP address move onto the next step!

Udemy Course created by @NahamSec | Labs created By @adamtlangley

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/NahamStore/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/NahamStore/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
