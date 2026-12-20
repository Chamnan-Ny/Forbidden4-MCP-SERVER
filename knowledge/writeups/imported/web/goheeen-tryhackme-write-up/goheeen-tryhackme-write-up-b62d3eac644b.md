# Vulnversity Write Up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35B597E543B09650`
> Repository: GohEeEn/TryHackMe-Write-Up
> Original path: vulnversity/README.md
> Source: https://github.com/GohEeEn/TryHackMe-Write-Up/blob/7cdb35f8e325d6bab1fec3912b81348ce6f0aebc/vulnversity/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** Unknown
**Difficulty:** 

## Description

Required OpenVPN to connect to corresponding server

## Concept

Required OpenVPN to connect to corresponding server

## Objective

Reproduce the documented solution for Vulnversity Write Up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- #1. Scan this box
- #4. How many ports will nmap scan if the flag -p-400 was used ?
- #2. What is the directory that has an upload form page ?
- Hint : Use the command

## Tools

nmap, gobuster, burpsuite, netcat, file

## Phases

### recon: #1. Scan this box

Perform the documented #1. Scan this box step.

```bash
nmap -sV
```

### flag_recovery: #4. How many ports will nmap scan if the flag -p-400 was used ?

Flag -p is used to do port scanning, to find out open port of the target host within a specified port range. Here is how to specify the port number range to be scanned :

```bash
-p     # Scan for specific port with that port_number
-p-    # Scan all ports within range 0 to port_number
-p-                 # Scan all ports possible
```

### exploitation: #2. What is the directory that has an upload form page ?

Option dir is used, since we are finding hidden directories Port 3333 is used, since it is where the web server running on

```bash
gobuster dir -u http://:3333 -w
```

### analysis: Hint : Use the command

4000 is a mode convention integer for constant S_ISUID, associated with _"setuid"_ Reference : https://unix.stackexchange.com/questions/145114/file-permission-with-setuid-and-octal-4000 It allows us to find out the way to be superuser on the host server

```bash
find / -user root -perm -4000 -exec ls -ldb {} \;
```

## Source

- Repository: `GohEeEn/TryHackMe-Write-Up`
- Path: `vulnversity/README.md`
- Commit: `7cdb35f8e325d6bab1fec3912b81348ce6f0aebc`
- URL: https://github.com/GohEeEn/TryHackMe-Write-Up/blob/7cdb35f8e325d6bab1fec3912b81348ce6f0aebc/vulnversity/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
