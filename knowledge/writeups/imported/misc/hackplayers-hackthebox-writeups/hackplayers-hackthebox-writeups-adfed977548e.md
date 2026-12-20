# TRACEBACK | Kaosam

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-358504ABB85FC274`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Traceback/kaosam-Traceback.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Traceback/kaosam-Traceback.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Port scanning results: Let's go to port 80: The website is actually a page modified by "hackers" who attacked the host. They also say they have left a webshell available for the entire network. If we go to inspect the source, we find this clue: Searching on Google I tried to search for famous Web Shell names and try to insert them in the url, but I had no positive results. Also, by enumerating with Dirbuster I was unable to enumerate anything useful. Reading on the Forum, however, I understood that it was necessary to "google" the entire sentence, which referred to a github repo containing web shells: https://github.com/TheBinitGhimire/Web-Shells Testing one by one, I finally found this (hav

## Concept

Port scanning results: Let's go to port 80: The website is actually a page modified by "hackers" who attacked the host. They also say they have left a webshell available for the entire network. If we go to inspect the source, we find this clue: Searching on Google I tried to search for famous Web Shell names and try to insert them in the url, but I had no positive results. Also, by enumerating with Dirbuster I was unable to enumerate anything useful. Reading on the Forum, however, I understood that it was necessary to "google" the entire sentence, which referred to a github repo containing web shells: https://github.com/TheBinitGhimire/Web-Shells Testing one by one, I finally found this (hav

## Objective

Reproduce the documented solution for TRACEBACK | Kaosam and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- https://www.hackthebox.eu/home/users/profile/149676
- https://www.hackthebox.eu/home/users/profile/149676 (command 2)
- https://www.hackthebox.eu/home/users/profile/149676 (command 3)

## Tools

netcat, python, file

## Phases

### analysis: https://www.hackthebox.eu/home/users/profile/149676

Port scanning results: Let's go to port 80: The website is actually a page modified by "hackers" who attacked the host. They also say they have left a webshell available for the entire network. If we go to inspect the source, we find this clue: Searching on Google I tried to search for famous Web Shell names and try to insert them in the url, but I had no positive results. Also, by enumerating with Dirbuster I was unable to enumerate anything useful. Reading on the Forum, however, I understood t

```bash
sudo -u sysadmin / home / sysadmin / luvit test.lua
```

**Expected:** local test = io.open("/home/sysadmin/.ssh/authorized_keys", "a")
...
test:write("YOUR PUBLIC KEY")
...
test:close()
...
FILE="/root/root.txt"

### analysis: https://www.hackthebox.eu/home/users/profile/149676 (command 2)

Port scanning results: Let's go to port 80: The website is actually a page modified by "hackers" who attacked the host. They also say they have left a webshell available for the entire network. If we go to inspect the source, we find this clue: Searching on Google I tried to search for famous Web Shell names and try to insert them in the url, but I had no positive results. Also, by enumerating with Dirbuster I was unable to enumerate anything useful. Reading on the Forum, however, I understood t

```bash
echo "*** File - $FILE contents ***"
```

**Expected:** local test = io.open("/home/sysadmin/.ssh/authorized_keys", "a")
...
test:write("YOUR PUBLIC KEY")
...
test:close()
...
FILE="/root/root.txt"

### analysis: https://www.hackthebox.eu/home/users/profile/149676 (command 3)

Port scanning results: Let's go to port 80: The website is actually a page modified by "hackers" who attacked the host. They also say they have left a webshell available for the entire network. If we go to inspect the source, we find this clue: Searching on Google I tried to search for famous Web Shell names and try to insert them in the url, but I had no positive results. Also, by enumerating with Dirbuster I was unable to enumerate anything useful. Reading on the Forum, however, I understood t

```bash
cat $FILE
```

**Expected:** local test = io.open("/home/sysadmin/.ssh/authorized_keys", "a")
...
test:write("YOUR PUBLIC KEY")
...
test:close()
...
FILE="/root/root.txt"

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Traceback/kaosam-Traceback.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Traceback/kaosam-Traceback.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
