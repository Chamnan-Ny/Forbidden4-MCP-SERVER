# CASCADE | Kaosam

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F4F9BC2D739B5C01`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Cascade/kaosam-Cascade.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Cascade/kaosam-Cascade.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Port scanning results: The open ports are the most common on Windows machines (Kerberos, Ldap, Smb ...). Initially, I tried to make a zone-transfer request (DIG AXFR), but having found nothing I started with the most famous tools for Windows enumeration. With Enum4linux I got the list of users: Testing the list of users, written on a text file, I tried with crackmapexec to prove the validity of common passwords such as admin, passwords ... but the result was negative. So I tried ldapsearch: Once the naming context was obtained, I continued with the tool, saving the output to a file. Since there is a lot of information, I manually tried to search for keywords within the file, and I have found

## Concept

Port scanning results: The open ports are the most common on Windows machines (Kerberos, Ldap, Smb ...). Initially, I tried to make a zone-transfer request (DIG AXFR), but having found nothing I started with the most famous tools for Windows enumeration. With Enum4linux I got the list of users: Testing the list of users, written on a text file, I tried with crackmapexec to prove the validity of common passwords such as admin, passwords ... but the result was negative. So I tried ldapsearch: Once the naming context was obtained, I continued with the tool, saving the output to a file. Since there is a lot of information, I manually tried to search for keywords within the file, and I have found

## Objective

Reproduce the documented solution for CASCADE | Kaosam and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- https://www.hackthebox.eu/home/users/profile/149676
- VNC Password Decoder (vncpwd) tool by Luigi Auriemma

## Tools

file, smbclient, crackmapexec, evil-winrm, dig

## Phases

### analysis: https://www.hackthebox.eu/home/users/profile/149676

Port scanning results: The open ports are the most common on Windows machines (Kerberos, Ldap, Smb ...). Initially, I tried to make a zone-transfer request (DIG AXFR), but having found nothing I started with the most famous tools for Windows enumeration. With Enum4linux I got the list of users: Testing the list of users, written on a text file, I tried with crackmapexec to prove the validity of common passwords such as admin, passwords ... but the result was negative. So I tried ldapsearch: Once

```bash
echo "clk0bjVldmE=" | base64 -d
```

**Expected:** enum4linux -U {target_ip}
...
rY4n5eva
...
smbclient //{target_ip}/Data -U r.thompson

### exploitation: VNC Password Decoder (vncpwd) tool by Luigi Auriemma

Before testing the password with Evil-WinRM, let's open the other file, an HTML page, and get information that will surely be useful for the next steps: We know that in the past a TempAdmin user was temporarily created, having the same login credentials as the System Administrator. So, we will have to find a way to recover the TempAdmin password. The message immediately made me think of another file that I had found with smbclient, but that I had not initially considered important. It was the fo

Documented artifact:
Get-ADObject -filter 'isdeleted -eq $true -and name -ne "Deleted
Objects"' -includeDeletedObjects -property *

**Expected:** we see that we are enabled to visit a new share: Let's go back to smbclient and explore the content: It is an exe file, and seeing the other folders, it does "something" by connecting to a SQLite database.

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Cascade/kaosam-Cascade.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Cascade/kaosam-Cascade.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
