# The Bandit Surfer (THM Advent of Cyber '23 Side Quest 4 Difficulty: Hard)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93B1A728FF19335B`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_THM_AOC_Side_Quests/the_bandit_surfer/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_THM_AOC_Side_Quests/the_bandit_surfer/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2023 THM AOC Side Quests
**Difficulty:** 

## Description

To find the QR code that leads to this challenge you need to complete the task in Day 20 (DevSecOps Advent of Frostlings) of THM Advent of Cyber '23. Look around in the git repo files and you will find a calendar image that contains the qr code in it. Scan the QR code and you are in! Welcome to The Bandit Surfer!

## Concept

To find the QR code that leads to this challenge you need to complete the task in Day 20 (DevSecOps Advent of Frostlings) of THM Advent of Cyber '23. Look around in the git repo files and you will find a calendar image that contains the qr code in it. Scan the QR code and you are in! Welcome to The Bandit Surfer!

## Objective

Reproduce the documented solution for The Bandit Surfer (THM Advent of Cyber '23 Side Quest 4 Difficulty: Hard) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Bandit Surfer Introduction
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

nmap, gobuster, wget, netcat, python, file, git, dig

## Phases

### analysis: The Bandit Surfer Introduction

Ha! I've outdone meself, me hearty! After pokin' through every digital nook and cranny, crackin' a router wide open, and sneakin' into Frost-eau's laptop, I've unearthed every last secret, leadin' me straight to the heart of the icy storm. This is it, the moment I've been waitin' for since last year's icy fiasco – my shot at redemption in the frozen wilderness. But that sly detective Frost-eau is hot on my snowy trail. I gotta be quick as a hare and sly as a fox to stay ahead. Now, over on the o

**Expected:** *Question 1 - What is the user flag?*
*Question 2 - What is the root flag?*
*Question 3 - What is the yetikey4.txt flag?*

### exploitation: Solution

The first thing I did was run nmap on the IP address. We only have 2 ports to check out and there's not enough info to get into SSH on 22. Let's check out port 8000 in a browser. We find a website with 3 elf images you can download by clicking on them. I downloaded them all and used the typical stego tools to see if there was anything hidden inside. Nothing. Using gobuster I find 2 directories to explore. /console gives us a Console Locked login that needs a pin. /download gives us a No file sel

```bash
Gobuster dir -u http://rh:8000/ -w /usr/share/wordlists/gobuster/common.txt
===============================================================
Gobuster v3.6
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
Starting gobuster in directory enumeration mode
===============================================================
/console (Status: 200) [Size: 1563]
/download (Status: 200) [Size: 20]
Progress: 4614 / 4615 (99.98%)
===============================================================
```

**Expected:** 22/tcp open ssh OpenSSH 8.2p1** Ubuntu 4ubuntu0.9 (Ubuntu Linux; protocol 2.0)  
8000/tcp open http-alt Server: Werkzeug/3.0.0 Python/3.8.10
...
User mcskidy may run the following commands on proddb:
    (root) /usr/bin/bash /opt/check.sh
...
#!/bin/bash
. /opt/.bashrc
cd /home/mcskidy/

### exploitation: Solution (command 2)

The first thing I did was run nmap on the IP address. We only have 2 ports to check out and there's not enough info to get into SSH on 22. Let's check out port 8000 in a browser. We find a website with 3 elf images you can download by clicking on them. I downloaded them all and used the typical stego tools to see if there was anything hidden inside. Nothing. Using gobuster I find 2 directories to explore. /console gives us a Console Locked login that needs a pin. /download gives us a No file sel

Documented artifact:
rh:8000/download?id=1
rh:8000/download?id=2
rh:8000/download?id=3

**Expected:** 22/tcp open ssh OpenSSH 8.2p1** Ubuntu 4ubuntu0.9 (Ubuntu Linux; protocol 2.0)  
8000/tcp open http-alt Server: Werkzeug/3.0.0 Python/3.8.10
...
User mcskidy may run the following commands on proddb:
    (root) /usr/bin/bash /opt/check.sh
...
#!/bin/bash
. /opt/.bashrc
cd /home/mcskidy/

### exploitation: Solution (command 3)

The first thing I did was run nmap on the IP address. We only have 2 ports to check out and there's not enough info to get into SSH on 22. Let's check out port 8000 in a browser. We find a website with 3 elf images you can download by clicking on them. I downloaded them all and used the typical stego tools to see if there was anything hidden inside. Nothing. Using gobuster I find 2 directories to explore. /console gives us a Console Locked login that needs a pin. /download gives us a No file sel

Documented artifact:
probably_public_bits = [
    username,
    modname,
    getattr(app, '__name__', getattr(app.__class__, '__name__')),
    getattr(mod, '__file__', None),
]

private_bits = [
    str(uuid.getnode()),
    get_machine_id(),
]

**Expected:** 22/tcp open ssh OpenSSH 8.2p1** Ubuntu 4ubuntu0.9 (Ubuntu Linux; protocol 2.0)  
8000/tcp open http-alt Server: Werkzeug/3.0.0 Python/3.8.10
...
User mcskidy may run the following commands on proddb:
    (root) /usr/bin/bash /opt/check.sh
...
#!/bin/bash
. /opt/.bashrc
cd /home/mcskidy/

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_THM_AOC_Side_Quests/the_bandit_surfer/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_THM_AOC_Side_Quests/the_bandit_surfer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
