# Bolt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2C5E6C87BF364E06`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Bolt.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Bolt.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

found port 22, 80, 8000 password found in (source code) Content Management System (CMS). These web applications are used to manage content on a website. For example, blogs, news sites, e-commerce sites and more! * gobuster, feroxbuster nothing so search on Google like *bolt cms default login page* then Go to the login page at http:\//yourdomain.com/bolt Sign up with your: Username or email. login to IP:8000/bolt/login with Bolt:boltadmin123 and get version CMS *Bolt 3.7.1* bolt CMS 3.7.0

## Concept

found port 22, 80, 8000 password found in (source code) Content Management System (CMS). These web applications are used to manage content on a website. For example, blogs, news sites, e-commerce sites and more! * gobuster, feroxbuster nothing so search on Google like *bolt cms default login page* then Go to the login page at http:\//yourdomain.com/bolt Sign up with your: Username or email. login to IP:8000/bolt/login with Bolt:boltadmin123 and get version CMS *Bolt 3.7.1* bolt CMS 3.7.0

## Objective

Reproduce the documented solution for Bolt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Metasploit
- Metasploit (command 2)
- Metasploit (command 3)

## Tools

gobuster, feroxbuster

## Phases

### analysis: Metasploit

use 0

**Expected:** msfconsole -q
...
search bolt
...
==<REDACTED_FLAG>==

- What port number has a web server with a CMS running? *8000*
- What is the username we can find in the CMS? *Bolt*
- What is the password we can find for the username? *boltadmin123*
- What version of the CMS is installed on the server? (Ex: Name 1.1.1) *Bolt 3.7.1*
- There's an exploit for a previous version of this CMS, which allows authenticated RCE. Find it on Exploit DB. What's its EDB-ID? *48296*
- Metasploit recently added an exploit module for this vulnerability. What's the full path for this exploit? (Ex: exploit/....)
Note: If you can't find the exploit module its most likely because your metasploit isn't updated. Run `apt update` then `apt install metasploit-framework`
*exploit/unix/webapp/bolt_authenticated_rce*
- Set the LHOST, LPORT, RHOST, USERNAME, PASSWORD in msfconsole before running the exploit *No answer needed*
- Look for flag.txt inside the machine. *<REDACTED_FLAG>*

[[Break Out The Cage]]

### analysis: Metasploit (command 2)

use 0

**Expected:** msfconsole -q
...
search bolt
...
==<REDACTED_FLAG>==

- What port number has a web server with a CMS running? *8000*
- What is the username we can find in the CMS? *Bolt*
- What is the password we can find for the username? *boltadmin123*
- What version of the CMS is installed on the server? (Ex: Name 1.1.1) *Bolt 3.7.1*
- There's an exploit for a previous version of this CMS, which allows authenticated RCE. Find it on Exploit DB. What's its EDB-ID? *48296*
- Metasploit recently added an exploit module for this vulnerability. What's the full path for this exploit? (Ex: exploit/....)
Note: If you can't find the exploit module its most likely because your metasploit isn't updated. Run `apt update` then `apt install metasploit-framework`
*exploit/unix/webapp/bolt_authenticated_rce*
- Set the LHOST, LPORT, RHOST, USERNAME, PASSWORD in msfconsole before running the exploit *No answer needed*
- Look for flag.txt inside the machine. *<REDACTED_FLAG>*

[[Break Out The Cage]]

### analysis: Metasploit (command 3)

use 0

**Expected:** msfconsole -q
...
search bolt
...
==<REDACTED_FLAG>==

- What port number has a web server with a CMS running? *8000*
- What is the username we can find in the CMS? *Bolt*
- What is the password we can find for the username? *boltadmin123*
- What version of the CMS is installed on the server? (Ex: Name 1.1.1) *Bolt 3.7.1*
- There's an exploit for a previous version of this CMS, which allows authenticated RCE. Find it on Exploit DB. What's its EDB-ID? *48296*
- Metasploit recently added an exploit module for this vulnerability. What's the full path for this exploit? (Ex: exploit/....)
Note: If you can't find the exploit module its most likely because your metasploit isn't updated. Run `apt update` then `apt install metasploit-framework`
*exploit/unix/webapp/bolt_authenticated_rce*
- Set the LHOST, LPORT, RHOST, USERNAME, PASSWORD in msfconsole before running the exploit *No answer needed*
- Look for flag.txt inside the machine. *<REDACTED_FLAG>*

[[Break Out The Cage]]

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Bolt.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Bolt.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
