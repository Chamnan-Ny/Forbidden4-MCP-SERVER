# Mr. Robot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B05B570755ACCC4F`
> Repository: ChrisPritchard/ctf-writeups
> Original path: tryhackme-rooms/mrrobot.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/mrrobot.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** TryHackMe
**Difficulty:** 

## Description

nmap -p {target_ip} reveals: Both website addresses loaded a sort of qausi-terminal in the browser, something that looks like it was maybe copied from a promotional site for the show. Nikto on the http site revealed: robots.txt contained: Giving me an easy first key of 073403c8a58a1f80d943455fb30724b9 fsocity.dic (note the mispelled society) seemed to be a show-focused wordlist. Hmm...

## Concept

nmap -p {target_ip} reveals: Both website addresses loaded a sort of qausi-terminal in the browser, something that looks like it was maybe copied from a promotional site for the show. Nikto on the http site revealed: robots.txt contained: Giving me an easy first key of 073403c8a58a1f80d943455fb30724b9 fsocity.dic (note the mispelled society) seemed to be a show-focused wordlist. Hmm...

## Objective

With the password I could log into the wordpress admin site. First objective was to get some sort of web shell, or basically to get the ability to execute commands as the web site user. I'm sure there are plenty of ways of doing this, but for me after poking about the interface, I found the ability to edit plugin / template pages. I used this to inject a shell into 404.php. After that I could browse to a nonsense url, like /hello, and get the 404 page with my prompt in it. With the shell I was able to see I was running as daemon, but with seemingly no rights to the local web folder other than to read it. The home directory contained a folder for user robot, in which was two files: the second

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon
- getting a web shell and aiming for a real shell

## Tools

nmap, nikto, netcat, python, strings, file, hydra

## Phases

### recon: Recon

nmap -p {target_ip} reveals: Both website addresses loaded a sort of qausi-terminal in the browser, something that looks like it was maybe copied from a promotional site for the show. Nikto on the http site revealed: robots.txt contained: Giving me an easy first key of 073403c8a58a1f80d943455fb30724b9 fsocity.dic (note the mispelled society) seemed to be a show-focused wordlist. Hmm...

Documented artifact:
- Nikto v2.1.6
---------------------------------------------------------------------------
+ Target IP:          {target_ip}
+ Target Hostname:    {target_ip}
+ Target Port:        80
+ Start Time:         2020-04-30 04:30:32 (GMT0)
---------------------------------------------------------------------------
+ Server: Apache
+ The X-XSS-Protection header is not defined. This header can hint to the user agent to protect against some forms of XSS
+ The X-Content-Type-Options header is not set. This could allow the user agent to render the content of the site in a different fashion to the MIME type
+ Retrieved x-powered-by header: PHP/5.5.29
+ No CGI Directories found (use '-C all' to force check all possible dirs)
+ Uncommon header 'tcn' found, with contents: list
+ Apache mod_negotiation is enabled with MultiViews, which allows attackers to easily brute force file names. See http://www.wisec.it/sectou.php?id=4698ebdc59d15. The following alternatives for 'index' were found: index.html, index.php
+ OSVDB-3092: /admin/: This might be interesting...
+ OSVDB-3092: /readme: This m

**Expected:** Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-30 04:22 UTC
Nmap scan report for ip-10-10-156-16.eu-west-1.compute.internal ({target_ip})
Host is up (0.00040s latency).
Not shown: 65532 filtered ports
PORT    STATE  SERVICE
22/tcp  closed ssh
80/tcp  open   http
443/tcp open   https
MAC Address: 02:07:5E:78:45:78 (Unknown)
...
User-agent: *
fsocity.dic
key-1-of-3.txt

### exploitation: getting a web shell and aiming for a real shell

With the password I could log into the wordpress admin site. First objective was to get some sort of web shell, or basically to get the ability to execute commands as the web site user. I'm sure there are plenty of ways of doing this, but for me after poking about the interface, I found the ability to edit plugin / template pages. I used this to inject a shell into 404.php. After that I could browse to a nonsense url, like /hello, and get the 404 page with my prompt in it. With the shell I was a

**Expected:** total 8
-r-------- 1 robot robot 33 Nov 13  2015 key-2-of-3.txt
-rw-r--r-- 1 robot robot 39 Nov 13  2015 password.raw-md5

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `tryhackme-rooms/mrrobot.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/mrrobot.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
