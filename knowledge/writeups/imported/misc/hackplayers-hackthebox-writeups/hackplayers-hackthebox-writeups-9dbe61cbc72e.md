# medium com.pdf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0599C10CFEB3ED8`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Sense/drx51-sense.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Sense/drx51-sense.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

The machine “SENSE” was retired. We are going to talk about the way to catch the flags. As you know Hackthebox is a site where there are all kinds of virtual machines vulnerable to practice pentesting without making reports like in penetration tester real life. I was intrigued by the name of the machine and by the OS. I was wondering if it could be a firewall. I thought that it can be PFSENSE ( the OpenSource Firewall) and in the reality the “ PF “ letters were retired ;) The machine LOGO The address of the target machine is at {target_ip}

## Concept

The machine “SENSE” was retired. We are going to talk about the way to catch the flags. As you know Hackthebox is a site where there are all kinds of virtual machines vulnerable to practice pentesting without making reports like in penetration tester real life. I was intrigued by the name of the machine and by the OS. I was wondering if it could be a firewall. I thought that it can be PFSENSE ( the OpenSource Firewall) and in the reality the “ PF “ letters were retired ;) The machine LOGO The address of the target machine is at {target_ip}

## Objective

Reproduce the documented solution for medium com.pdf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- WriteUp of SENSE : HTB
- Exploitation

## Tools

nmap, curl, file, openssl

## Phases

### analysis: WriteUp of SENSE : HTB

The machine “SENSE” was retired. We are going to talk about the way to catch the flags. As you know Hackthebox is a site where there are all kinds of virtual machines vulnerable to practice pentesting without making reports like in penetration tester real life. I was intrigued by the name of the machine and by the OS. I was wondering if it could be a firewall. I thought that it can be PFSENSE ( the OpenSource Firewall) and in the reality the “ PF “ letters were retired ;) The machine LOGO The ad

### exploitation: Exploitation

Let’s configure our exploit ! The configuration of the exploit in metasploit The exploit fired well So, we are in the system and get a meterpreter session. Cool, isn’t it ? The next and final step is to escalate our privileges to catch the flags We have 2 flags to find. The user flag and the root flag. The user flag : The user flag The root flag : The root flag

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Sense/drx51-sense.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Sense/drx51-sense.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
