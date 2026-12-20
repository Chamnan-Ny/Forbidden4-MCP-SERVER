# Daily Bugle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2EA67C8396781AE8`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Daily Bugle.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Daily%20Bugle.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Access the web server, who robbed the bank? spiderman*

## Concept

Access the web server, who robbed the bank? spiderman*

## Objective

Reproduce the documented solution for Daily Bugle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Deploy
- Obtain user and root

## Tools

nmap, sqlmap, netcat, python, file, john

## Phases

### analysis: Deploy

Access the web server, who robbed the bank? spiderman*

**Expected:** ┌──(kali㉿kali)-[~/skynet]
└─$ sudo nmap -sC -sV -T4 -A -Pn -sS -n -O {target_ip}
[sudo] password for kali: 
Starting Nmap 7.92 ( https://nmap.org ) at 2022-09-27 20:50 EDT
Nmap scan report for {target_ip}
Host is up (0.19s latency).
Not shown: 997 closed tcp ports (reset)
PORT     STATE SERVICE VERSION
22/tcp   open  ssh     OpenSSH 7.4 (protocol 2.0)
| ssh-hostkey: 
|   2048 68:ed:7b:19:7f:ed:14:e6:18:98:6d:c5:88:30:aa:e9 (RSA)
|   256 5c:d6:82:da:b2:19:e3:37:99:fb:96:82:08:70:ee:9d (ECDSA)
|_  256 d2:a9:75:cf:2f:1e:f5:44:4f:0b:13:c2:0f:d7:37:cc (ED25519)
80/tcp   open  http    Apache httpd 2.4.6 ((CentOS) PHP/5.6.40)
|_http-generator: Joomla! - Open Source Content Management
| http-robots.txt: 15 disallowed entries 
| /joomla/administrator/ /administrator/ /bin/ /cache/ 
| /cli/ /components/ /includes/ /installation/ /language/ 
|_/layouts/ /libraries/ /logs/ /modules/ /plugins/ /tmp/
|_http-title: Home
|_http-server-header: Apache/2.4.6 (CentOS) PHP/5.6.40
3306/tcp open  mysql

### analysis: Obtain user and root

What is the Joomla version? I wonder if this version of Joomla is vulnerable... 3.7.0* Instead of using SQLMap, why not use a python script!* What is Jonah's cracked password? SQLi & JohnTheRipper spiderman123* Now click on index.php and replace the content with the code from the PHP reverse shell you have downloaded (remember to put your IP address and port). Then click on Save. What is the user flag? <REDACTED_HASH>* What is the root flag? https://gtfobins.github.io/ eec3d5329

**Expected:** http://{target_ip}/administrator/manifests/files/joomla.xml

3.7.0

or

http://{target_ip}/README.txt

1- What is this?
	* This is a Joomla! installation/upgrade package to version 3.x
	* Joomla! Official site: https://www.joomla.org
	* Joomla! 3.7 version history - https://docs.joomla.org/Joomla_3.7_version_history
	* Detailed changes in the Changelog: https://github.com/joomla/joomla-cms/commits/master

2- What is Joomla?
	* Joomla! is a Content Management System (CMS) which enables you to build Web sites and powerful online applications.
	* It's a free and Open Source software, distributed under the GNU General Public License version 2 or later.
	* This is a simple and powerful web server application and it requires a server with PHP and either MySQL, PostgreSQL or SQL Server to run.
	You can find full technical requirements here: https://downloads.joomla.org/technical-requirements.

joomscan --url http://{target_ip}

    ____  _____  _____  __  __  ___   ___

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Daily Bugle.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Daily%20Bugle.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
