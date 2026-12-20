# Kenobi tryhackme room writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-63F8E7D90E7EA75B`
> Repository: AkewakBiru/THM-writeups
> Original path: kenobi/writeup.md
> Source: https://github.com/AkewakBiru/THM-writeups/blob/365a705f400cc1ad42f549767e927aa8839f2eee/kenobi/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

nmap -p 445 --script=smb-enum-shares.nse,smb-enum-users.nse $ip enumeration result of p445 result shows 3 shares the anonymous share is accessible without any password

## Concept

nmap -p 445 --script=smb-enum-shares.nse,smb-enum-users.nse $ip enumeration result of p445 result shows 3 shares the anonymous share is accessible without any password

## Objective

Reproduce the documented solution for Kenobi tryhackme room writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumerating port 445 (smb)
- Enumerating port 445 (smb) (command 2)
- Enumerating port 111 (rpcbind)
- Enumerating port 111 (rpcbind) (command 2)

## Tools

nmap, netcat, file, smbclient

## Phases

### enumeration: Enumerating port 445 (smb)

nmap -p 445 --script=smb-enum-shares.nse,smb-enum-users.nse $ip enumeration result of p445 result shows 3 shares the anonymous share is accessible without any password

```bash
smbclient //$ip/anonymous -> listing the directory reveal a log.txt file.
```

### enumeration: Enumerating port 445 (smb) (command 2)

nmap -p 445 --script=smb-enum-shares.nse,smb-enum-users.nse $ip enumeration result of p445 result shows 3 shares the anonymous share is accessible without any password

```bash
smbget -R smb://$ip/anonymous # downloads every file found in the share recursively to the local machine
```

### enumeration: Enumerating port 111 (rpcbind)

result shows that the /var directory is mountable

```bash
nmap -p 111 --script=nfs-ls,nfs-statfs,nfs-showmount {target_ip}
```

### enumeration: Enumerating port 111 (rpcbind) (command 2)

result shows that the /var directory is mountable

```bash
sudo mount $ip:/var /tmp
```

## Source

- Repository: `AkewakBiru/THM-writeups`
- Path: `kenobi/writeup.md`
- Commit: `365a705f400cc1ad42f549767e927aa8839f2eee`
- URL: https://github.com/AkewakBiru/THM-writeups/blob/365a705f400cc1ad42f549767e927aa8839f2eee/kenobi/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
