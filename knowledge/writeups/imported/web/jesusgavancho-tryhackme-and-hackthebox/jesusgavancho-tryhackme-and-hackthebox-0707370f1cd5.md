# Web Enumeration

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4001F58985F62B3A`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Web Enumeration.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Web%20Enumeration.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to Web Enumeration! In this room, we'll be showcasing some of the most fundamental tools used in the enumeration stage of a web target. Good enumeration skills are vital in penetration testing -- how else are you supposed to know what you're targeting?! It is, however, rather easy to fall into rabbit holes. The tools we'll showcase will hopefully make this process easier. You'll be able to apply the knowledge gained for each tool on an Instance dedicated to each tool. Prerequisities for this lab You will need to be connected to the TryHackMe network if you are not using the TryHackMe AttackBox or Kali instance. Other than that, all you need is a good posture and some willpower! Note:

## Concept

Welcome to Web Enumeration! In this room, we'll be showcasing some of the most fundamental tools used in the enumeration stage of a web target. Good enumeration skills are vital in penetration testing -- how else are you supposed to know what you're targeting?! It is, however, rather easy to fall into rabbit holes. The tools we'll showcase will hopefully make this process easier. You'll be able to apply the knowledge gained for each tool on an Instance dedicated to each tool. Prerequisities for this lab You will need to be connected to the TryHackMe network if you are not using the TryHackMe AttackBox or Kali instance. Other than that, all you need is a good posture and some willpower! Note:

## Objective

Reproduce the documented solution for Web Enumeration and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1.3. Practical: Gobuster (Deploy #1)
- 1.3. Practical: Gobuster (Deploy #1) (command 2)
- 2.2. Practical: WPScan (Deploy #2)
- 3.2. Nikto Practical (Deploy #3)

## Tools

nmap, gobuster, dirb, nikto, curl, file, git

## Phases

### analysis: 1.3. Practical: Gobuster (Deploy #1)

Gobuster Challenges Now's your chance to check what you've learned. Deploy the VM, allow five minutes for it to fully deploy and answer the following questions! Good luck! You will also need to add "webenum.thm" to your /etc/hosts file to start off with like so: echo "{target_ip} webenum.thm" >> /etc/hosts You will also need to add any virtual hosts that you discover through the same way, before you can visit them in your browser i.e.: echo "{target_ip} mysubdomain.webenum.thm" >> /etc/hosts A

Documented artifact:
┌──(root㉿kali)-[/home/kali]
└─# echo "{target_ip} webenum.thm" >> /etc/hosts
                                                                          
┌──(root㉿kali)-[/home/kali]
└─# echo "{target_ip} mysubdomain.webenum.thm" >> /etc/hosts
                                                                          
┌──(root㉿kali)-[/home/kali]
└─# cat /etc/hosts         
127.0.0.1       localhost
{target_ip}       kali
{target_ip}   magician
{target_ip}   git.git-and-crumpets.thm
{target_ip}    hipflasks.thm hipper.hipflasks.thm
{target_ip}     raz0rblack raz0rblack.thm
{target_ip}    lab.enterprise.thm
{target_ip}     source
{target_ip}    CONTROLLER.local
{target_ip}     acmeitsupport.thm
{target_ip}    overwrite.uploadvulns.thm shell.uploadvulns.thm java.uploadvulns.thm annex.uploadvulns.thm magic.uploadvulns.thm jewel.uploadvulns.thm demo.uploadvulns.thm
{target_ip}   development.smag.thm
{target_ip}    mafialive.thm
{target_ip}    internal.thm
{target_ip}   retr

**Expected:** ┌──(kali㉿kali)-[~]
└─$ gobuster dir -u http://webenum.thm -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -t 64 
===============================================================
Gobuster v3.1.0
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                     http://webenum.thm
[+] Method:                  GET
[+] Threads:                 64
[+] Wordlist:                /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
[+] Negative Status codes:   404
[+] User Agent:              gobuster/3.1.0
[+] Timeout:                 10s
===============================================================
2022/10/03 17:13:21 Starting gobuster in directory enumeration mode
===============================================================
/images               (Status: 301) [Size: 311] [--> http://webenum.thm/images/]
Progress: 169 / 220561 (0.08%)                                            /
...
┌──(kali㉿kali)-[~]
└─$ gobuster dir -u http://webenum.thm/Changes/ -w /usr/share/wordlists/dirb/common.txt -t 64 -x.php,.html,.conf,.txt,.js,.css,.py
=============================================

### analysis: 1.3. Practical: Gobuster (Deploy #1) (command 2)

Gobuster Challenges Now's your chance to check what you've learned. Deploy the VM, allow five minutes for it to fully deploy and answer the following questions! Good luck! You will also need to add "webenum.thm" to your /etc/hosts file to start off with like so: echo "{target_ip} webenum.thm" >> /etc/hosts You will also need to add any virtual hosts that you discover through the same way, before you can visit them in your browser i.e.: echo "{target_ip} mysubdomain.webenum.thm" >> /etc/hosts A

Documented artifact:
┌──(kali㉿kali)-[~]
└─$ curl -s http://{target_ip}/VIDEO/flag.php    
<REDACTED_FLAG>

**Expected:** ┌──(kali㉿kali)-[~]
└─$ gobuster dir -u http://webenum.thm -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -t 64 
===============================================================
Gobuster v3.1.0
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                     http://webenum.thm
[+] Method:                  GET
[+] Threads:                 64
[+] Wordlist:                /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
[+] Negative Status codes:   404
[+] User Agent:              gobuster/3.1.0
[+] Timeout:                 10s
===============================================================
2022/10/03 17:13:21 Starting gobuster in directory enumeration mode
===============================================================
/images               (Status: 301) [Size: 311] [--> http://webenum.thm/images/]
Progress: 169 / 220561 (0.08%)                                            /
...
┌──(kali㉿kali)-[~]
└─$ gobuster dir -u http://webenum.thm/Changes/ -w /usr/share/wordlists/dirb/common.txt -t 64 -x.php,.html,.conf,.txt,.js,.css,.py
=============================================

### recon: 2.2. Practical: WPScan (Deploy #2)

Deploy the Instance attached to this task. You will need to add the {target_ip} and domain wpscan.thm to your /etc/hosts file like below: Replacing "DEPLOYED_INSTANCE_IP_HERE" with {target_ip} and waiting 5 minutes for the Instance to setup before scanning. Enumerate the site, what is the name of the theme that is detected as running? twentynineteen* WPScan says that this theme is out of date, what does it suggest is the number of the latest version? You may need to update your WPScan version.

**Expected:** ┌──(root㉿kali)-[/home/kali]
└─# echo '{target_ip} wpscan.thm' >> /etc/hosts

┌──(kali㉿kali)-[~]
└─$ wpscan --url http://wpscan.thm --enumerate t              
_______________________________________________________________
         __          _______   _____
         \ \        / /  __ \ / ____|
          \ \  /\  / /| |__) | (___   ___  __ _ _ __ ®
           \ \/  \/ / |  ___/ \___ \ / __|/ _` | '_ \
            \  /\  /  | |     ____) | (__| (_| | | | |
             \/  \/   |_|    |_____/ \___|\__,_|_| |_|

         WordPress Security Scanner by the WPScan Team
                         Version 3.8.22
       Sponsored by Automattic - https://automattic.com/
       @_WPScan_, @ethicalhack3r, @erwan_lr, @firefart
_______________________________________________________________

[+] URL: http://wpscan.thm/ [{target_ip}]
[+] Started: Mon Oct  3 18:58:16 2022

Interesting Finding(s):

[+] Headers
 | Interesting Entry: Server: Apache/2.4.29 (Ubuntu)
 | Found By: Headers (Passive Detect

### analysis: 3.2. Nikto Practical (Deploy #3)

Deploy the Instance attached to this task. Allow five minutes for it to fully deploy before you begin your Nikto scans! Use Nikto to assess the ports on MACHINE_IP to answer the following questions: What is the name & version of the web server that Nikto has determined running on port 80? Provide the full answer from the output Apache/2.4.7* There is another web server running on another port. What is the name & version of this web server? Ensure you have waited 5 minutes for the Instance to ful

Documented artifact:
──(kali㉿kali)-[~]
└─$ nikto -h {target_ip} -p 80 
- Nikto v2.1.6
---------------------------------------------------------------------------
+ Target IP:          {target_ip}
+ Target Hostname:    {target_ip}
+ Target Port:        80
+ Start Time:         2022-10-03 19:46:32 (GMT-4)
---------------------------------------------------------------------------
+ Server: Apache/2.4.7 (Ubuntu)
+ The anti-clickjacking X-Frame-Options header is not present.
+ The X-XSS-Protection header is not defined. This header can hint to the user agent to protect against some forms of XSS
+ The X-Content-Type-Options header is not set. This could allow the user agent to render the content of the site in a different fashion to the MIME type

┌──(kali㉿kali)-[~]
└─$ nikto -h {target_ip} -p 80,8000,8080
- Nikto v2.1.6
---------------------------------------------------------------------------
+ No web server found on {target_ip}:8000
----------------------------------------------------

**Expected:** output Apache/2.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Web Enumeration.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Web%20Enumeration.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
