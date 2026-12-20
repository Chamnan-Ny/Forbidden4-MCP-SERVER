# NEST | Kaosam

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D973B2A8D67C07F8`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Nest/kaosam-Nest.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Nest/kaosam-Nest.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Let’s start with a port scanning: With enum4linux we try to get the list of users: The results are negative. So, let's try to connect with anonymous authentication with smbclient: We proceed with the enumeration until we find a file called Welcome Email.txt: By downloading the file with the get command, we have some credentials: By reconnecting with smbclient, as a TempUser user, with the credentials just obtained, we can navigate within the Data folder. Going to the \IT\Configs\RU Scanner\ path, we can download the RU_config.xml file, with the c.smith encrypted credentials: Instead in the path \IT\Configs\NotepadPlusPlus, there is the config.xml file, of the Notepad ++ application, and ther

## Concept

Let’s start with a port scanning: With enum4linux we try to get the list of users: The results are negative. So, let's try to connect with anonymous authentication with smbclient: We proceed with the enumeration until we find a file called Welcome Email.txt: By downloading the file with the get command, we have some credentials: By reconnecting with smbclient, as a TempUser user, with the credentials just obtained, we can navigate within the Data folder. Going to the \IT\Configs\RU Scanner\ path, we can download the RU_config.xml file, with the c.smith encrypted credentials: Instead in the path \IT\Configs\NotepadPlusPlus, there is the config.xml file, of the Notepad ++ application, and ther

## Objective

Reproduce the documented solution for NEST | Kaosam and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- https://www.hackthebox.eu/home/users/profile/149676

## Tools

file, smbclient, impacket

## Phases

### analysis: https://www.hackthebox.eu/home/users/profile/149676

Let’s start with a port scanning: With enum4linux we try to get the list of users: The results are negative. So, let's try to connect with anonymous authentication with smbclient: We proceed with the enumeration until we find a file called Welcome Email.txt: By downloading the file with the get command, we have some credentials: By reconnecting with smbclient, as a TempUser user, with the credentials just obtained, we can navigate within the Data folder. Going to the \IT\Configs\RU Scanner\ path

**Expected:** enum4linux -a {target_ip}
...
Username: TempUser
...
Password: <REDACTED_SECRET>
...

389
c.smith
fTEzAfYDoz1YzkqhQkH6GQFYKp1XY5hm7bjOP86yYxE=

...

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Nest/kaosam-Nest.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Nest/kaosam-Nest.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
