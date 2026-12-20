# Write Up Bank

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BCF8A319F75B43BF`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Bank/IceL0rd-Bank.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Bank/IceL0rd-Bank.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

find / -perm -u=s -type f 2>/dev/null By just simple run the binary we are root. /var/htb/bin/emergency whoami && ifconfig && cat root.txt

## Concept

find / -perm -u=s -type f 2>/dev/null By just simple run the binary we are root. /var/htb/bin/emergency whoami && ifconfig && cat root.txt

## Objective

find / -perm -u=s -type f 2>/dev/null By just simple run the binary we are root. /var/htb/bin/emergency whoami && ifconfig && cat root.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Post-Exploitation

## Tools

nmap, gobuster, burpsuite, file, dig

## Phases

### exploitation: Exploitation

Now we can upload an PHP file in order to gain a reverse shell. But before we do that let ’ s take a look at the page source code. We need to replace the .php extension to .htb to get a reverse shell. We need to rename the file. mv php-reverse-shell.php php-reverse-shell.htb Now we can upload it. Then we need to change the response header again. After we changed the response header we can see that our php file is successfully uploaded. In order to get a user level shell, we click on ‘ Click Here

### exploitation: Post-Exploitation

After some basic enumeration, I found a unusual SUID binary is set on /var/htb/bin/emergency .

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Bank/IceL0rd-Bank.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Bank/IceL0rd-Bank.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
