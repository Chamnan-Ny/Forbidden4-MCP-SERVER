# SERVMON | Kaosam

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-345F579270695B82`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Servmon/kaosam-Servmon.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Servmon/kaosam-Servmon.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Let's start with a standard nmap scan: If we connect with FTP through anonymous user we can obtain, by downloading them with "get", two files inside two folders, respectively of Nadine and Nathan users: The first file, Confidential.txt, contains the following message: The second, Notes_to_do.txt, contains reminders on the aspects of the system to be updated: This makes us understand that on Nathan's Desktop there are login credentials, and that the NVMS service is publicly accessible. By connecting on port 80 we find the login portal of the service: ExploitDB contains the exploit concerning a possible Directory Traversal: https://www.exploit-db.com/exploits/47774 If we try to intercept the r

## Concept

Let's start with a standard nmap scan: If we connect with FTP through anonymous user we can obtain, by downloading them with "get", two files inside two folders, respectively of Nadine and Nathan users: The first file, Confidential.txt, contains the following message: The second, Notes_to_do.txt, contains reminders on the aspects of the system to be updated: This makes us understand that on Nathan's Desktop there are login credentials, and that the NVMS service is publicly accessible. By connecting on port 80 we find the login portal of the service: ExploitDB contains the exploit concerning a possible Directory Traversal: https://www.exploit-db.com/exploits/47774 If we try to intercept the r

## Objective

Reproduce the documented solution for SERVMON | Kaosam and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- https://www.hackthebox.eu/home/users/profile/149676

## Tools

nmap, burpsuite, curl, wget, netcat, file, crackmapexec

## Phases

### analysis: https://www.hackthebox.eu/home/users/profile/149676

Let's start with a standard nmap scan: If we connect with FTP through anonymous user we can obtain, by downloading them with "get", two files inside two folders, respectively of Nadine and Nathan users: The first file, Confidential.txt, contains the following message: The second, Notes_to_do.txt, contains reminders on the aspects of the system to be updated: This makes us understand that on Nathan's Desktop there are login credentials, and that the NVMS service is publicly accessible. By connect

```bash
ssh Nadine@{target_ip}
```

**Expected:** Nathan,
...
I left your Passwords.txt file on your Desktop. Please remove this once
you have edited it yourself and place it back into the secure folder.
...
Regards
...
Nadine
...
1) Change the password for NVMS - Complete
...
2) Lock down the NSClient Access - Complete
...
3) Upload the passwords
...
4) Remove public access to NVMS
...
5) Place the secret files in SharePoint

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Servmon/kaosam-Servmon.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Servmon/kaosam-Servmon.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
