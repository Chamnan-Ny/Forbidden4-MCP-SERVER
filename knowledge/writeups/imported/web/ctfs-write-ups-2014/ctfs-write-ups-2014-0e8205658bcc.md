# D-CTF 2014: Exploit 100 – Nuclear

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D532490C3A5B0BB`
> Repository: ctfs/write-ups-2014
> Original path: d-ctf-2014/exploit-100/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/exploit-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** D CTF 2014
**Difficulty:** 

## Description

Exploit the local path inclusion vulnerability in the ColdFusion admin panel: This gets you an MD5 hash, which is the hash of the password ~Coldfusion. Now you can use the ColdFusion admin panel to add a ‘scheduled task’ to fetch your JSP/PHP/CFM shell and put it in a web-exposed directory. We used a simple reverse shell in combination with nc -v -n -l -p 4444. Once you have a shell, start digging. The flag is in C:\Documents and Settings\admin\Desktop\paranoia.jpg and looks like this: The file name hints at paranoia.jar which is a steganography tool. Using that tool (or another stenography tool) with the provided image and the key That's the most evilest thing I can imagine. we find the fla

## Concept

Exploit the local path inclusion vulnerability in the ColdFusion admin panel: This gets you an MD5 hash, which is the hash of the password ~Coldfusion. Now you can use the ColdFusion admin panel to add a ‘scheduled task’ to fetch your JSP/PHP/CFM shell and put it in a web-exposed directory. We used a simple reverse shell in combination with nc -v -n -l -p 4444. Once you have a shell, start digging. The flag is in C:\Documents and Settings\admin\Desktop\paranoia.jpg and looks like this: The file name hints at paranoia.jar which is a steganography tool. Using that tool (or another stenography tool) with the provided image and the key That's the most evilest thing I can imagine. we find the fla

## Objective

Reproduce the documented solution for D-CTF 2014: Exploit 100 – Nuclear and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

netcat, file

## Phases

### analysis: Write-up

Exploit the local path inclusion vulnerability in the ColdFusion admin panel: This gets you an MD5 hash, which is the hash of the password ~Coldfusion. Now you can use the ColdFusion admin panel to add a ‘scheduled task’ to fetch your JSP/PHP/CFM shell and put it in a web-exposed directory. We used a simple reverse shell in combination with nc -v -n -l -p 4444. Once you have a shell, start digging. The flag is in C:\Documents and Settings\admin\Desktop\paranoia.jpg and looks like this: The file

Documented artifact:
http://{target_ip}/CFIDE/administrator/enter.cfm?locale=../../../../../../../../../../ColdFusion8/lib/password.properties%00en

**Expected:** The Cold War is over but Cold War thinking survives.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `d-ctf-2014/exploit-100/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/exploit-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
