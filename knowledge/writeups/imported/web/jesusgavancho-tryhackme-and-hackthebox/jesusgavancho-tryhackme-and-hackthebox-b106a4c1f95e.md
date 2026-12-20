# Cyber Scotland 2021

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D0B5253C8A22575`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Cyber Scotland 2021.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Cyber%20Scotland%202021.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Cyber Scotland 2021.md
**Difficulty:** 

## Description

Follow along tutorials for Scottish Cyberweek Demos

## Concept

Follow along tutorials for Scottish Cyberweek Demos

## Objective

Reproduce the documented solution for Cyber Scotland 2021 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Using TryHackMe
- Social Engineering Toolkit
- Wordpress Hacking

## Tools

python, file

## Phases

### analysis: **Using TryHackMe**

Start Machine TryHackMe TryHackMe is a cybersecurity training company which allows you to deploy vulnerable machines in the cloud. There are a huge range of "rooms" (pages on the site which contain teaching content and/or a challenge) already on the site; however, it is also possible to create private content for a specific use, which is what we've built for you here! ﻿Deployable Machines One of the biggest strengths of TryHackMe is the ability to upload and deploy vulnerable machines in the clo

Documented artifact:
root@ip-10-10-245-241:~# echo "{target_ip} repairshop.sbrc" >> /etc/hosts
root@ip-10-10-245-241:~# echo "127.0.0.1 fonts.googleapis.com" >> /etc/hosts
root@ip-10-10-245-241:~# tail /etc/hosts
127.0.0.1	localhost
{target_ip}	tryhackme.lan	tryhackme

# The following lines are desirable for IPv6 capable hosts
::1     localhost ip6-localhost ip6-loopback
ff02::1 ip6-allnodes
ff02::2 ip6-allrouters
{target_ip} repairshop.sbrc
127.0.0.1 fonts.googleapis.com

### analysis: **Social Engineering Toolkit**

Now that you understand the basics of TryHackMe it's time for us to do some hacking of our own. This task will demonstrate how attackers can impersonate legitimate services in order to steal customers' personal information. Often hackers will create fake emails pretending to be a bank or online retailer asking users to click on a link and log into their account. The link will lead to a website that looks just like the genuine one but it's actually a fake, owned by the hacker and used to simply t

**Expected:** root@ip-10-10-245-241:~# whoami
root
root@ip-10-10-245-241:~# cat /etc/setoolkit/set.config
##################################################################################################
##################################################################################################
##                                                                                              ##
## The following config file will allow you to customize settings within                        ##
## the Social-Engineer Toolkit. The lines that do not have comment code		            ##
## ("#") are the fields you want to toy with. They are pretty easy to		                ##
## understand.									                                        ##
##										                                                        ##
## The Metasploit path is the default path for where Metasploit is located.	            ##
## Metasploit is required for SET to function properly.				                        ##
##

### analysis: **Wordpress Hacking**

Wordpress is an easy-to-use Content Management System (CMS) which has been used to build a vast number of websites world-wide. Unfortunately, it can be relatively easy to hack if out of date or configured incorrectly. There are three main things which can lead to the compromise of a Wordpress site: Human Error: There is a common saying in hacker circles:- "The weakest link is the human link". This is very often the case. For example, if a site administrator happens to have a weak password then t

**Expected:** root@ip-10-10-245-241:/etc/setoolkit# wpscan --url http://repairshop.sbrc --no-update -e u
_______________________________________________________________
         __          _______   _____
         \ \        / /  __ \ / ____|
          \ \  /\  / /| |__) | (___   ___  __ _ _ __ ®
           \ \/  \/ / |  ___/ \___ \ / __|/ _` | '_ \
            \  /\  /  | |     ____) | (__| (_| | | | |
             \/  \/   |_|    |_____/ \___|\__,_|_| |_|

         WordPress Security Scanner by the WPScan Team
                         Version 3.8.7
       Sponsored by Automattic - https://automattic.com/
       @_WPScan_, @ethicalhack3r, @erwan_lr, @firefart
_______________________________________________________________

[+] URL: http://repairshop.sbrc/ [{target_ip}]
[+] Started: Thu Feb 16 05:11:45 2023

Interesting Finding(s):

[+] Headers
 | Interesting Entries:
 |  - Server: Apache/2.4.37 (centos)
 |  - X-Powered-By: PHP/7.2.24
 | Found By: Headers (Passive Detection)
 | Confidence: 100%

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Cyber Scotland 2021.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Cyber%20Scotland%202021.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
