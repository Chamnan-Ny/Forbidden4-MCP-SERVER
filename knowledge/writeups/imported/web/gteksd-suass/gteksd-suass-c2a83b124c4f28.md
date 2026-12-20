# Pickle Rick - A Rick and Morty CTF. Help turn Rick back into a human! - Let's Start

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E621EB8E0ABFC8C`
> Repository: GTekSD/SUASS
> Original path: CTF-Labs/TryHackMe/Pickle_Rick.md
> Source: https://github.com/GTekSD/SUASS/blob/3b34d746d7d4b257c1a040763e0c6d3611decd3d/CTF-Labs/TryHackMe/Pickle_Rick.md#lets-start
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

let's open this MACHINE_IP into the browser view-source:http://{target_ip}/

## Concept

let's open this MACHINE_IP into the browser view-source:http://{target_ip}/

## Objective

Apply the documented Let's Start technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- let's open this MACHINE_IP into the browser view-source:http://{target_ip}/
- Let's Start

## Tools

ffuf

## Phases

### analysis: Recognize Let's Start

let's open this MACHINE_IP into the browser view-source:http://{target_ip}/

### exploitation: Let's Start

Apply the documented let's start technique with challenge-specific parameters and inspect the result.

Documented artifact:

  Rick is sup4r cool
  
  
  
  
  
  
  .jumbotron {
    background-image: url("assets/rickandmorty.jpeg");
    background-size: cover;
    height: 340px;
  }
  

  
    
    Help Morty!
    Listen Morty... I need your help, I've turned myself into a pickle again and this time I can't change back!
    I need you to *BURRRP*....Morty, logon to my computer and find the last three secret ingredients to finish my pickle-reverse potion. The only problem is,
    I have no idea what the *BURRRRRRRRP*, password was! Help Morty, Help!

### analysis: Let's Start (implementation 2)

Apply the documented let's start technique with challenge-specific parameters and inspect the result.

**Expected:** ┌──(root㉿gteksd)-[/home/gteksd]
└─# ffuf -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -u http://{target_ip}/FUZZ -c 

        /'___\  /'___\           /'___\       
       /\ \__/ /\ \__/  __  __  /\ \__/       
       \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\      
        \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/      
         \ \_\   \ \_\  \ \____/  \ \_\       
          \/_/    \/_/   \/___/    \/_/       

       v2.0.0-dev
________________________________________________

 :: Method           : GET
 :: URL              : http://{target_ip}/FUZZ
 :: Wordlist         : FUZZ: /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
 :: Follow redirects : false
 :: Calibration      : false
 :: Timeout          : 10
 :: Threads          : 40
 :: Matcher          : Response status: 200,204,301,302,307,401,403,405,500
________________________________________________

[Status: 301, Size: 313, Words: 20, Lines: 10, Duration: 126ms]
    * FUZZ: assets
[Status: 200, Size: 17, Words: 17, Lines: 1, Duration: 98ms]
    * FUZZ: robots.txt
[Status: 403, Size: 299, Words: 54, Lines: 4, Duration: 102ms]
    * FUZZ: server-status

### analysis: Let's Start (implementation 3)

Apply the documented let's start technique with challenge-specific parameters and inspect the result.

**Expected:** Index of /assets
[ICO]	Name	Last modified	Size	Description
[PARENTDIR]	Parent Directory	 	- 	 
[TXT]	bootstrap.min.css	2019-02-10 16:37 	119K	 
[ ]	bootstrap.min.js	2019-02-10 16:37 	37K	 
[IMG]	fail.gif	2019-02-10 16:37 	49K	 
[ ]	jquery.min.js	2019-02-10 16:37 	85K	 
[IMG]	picklerick.gif	2019-02-10 16:37 	222K	 
[IMG]	portal.jpg	2019-02-10 16:37 	50K	 
[IMG]	rickandmorty.jpeg	2019-02-10 16:37 	488K	 
Apache/2.4.18 (Ubuntu) Server at {target_ip} Port 80

## Source

- Repository: `GTekSD/SUASS`
- Path: `CTF-Labs/TryHackMe/Pickle_Rick.md`
- Commit: `3b34d746d7d4b257c1a040763e0c6d3611decd3d`
- URL: https://github.com/GTekSD/SUASS/blob/3b34d746d7d4b257c1a040763e0c6d3611decd3d/CTF-Labs/TryHackMe/Pickle_Rick.md#lets-start
- Source: https://github.com/GTekSD/SUASS/blob/3b34d746d7d4b257c1a040763e0c6d3611decd3d/CTF-Labs/TryHackMe/Pickle_Rick.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
