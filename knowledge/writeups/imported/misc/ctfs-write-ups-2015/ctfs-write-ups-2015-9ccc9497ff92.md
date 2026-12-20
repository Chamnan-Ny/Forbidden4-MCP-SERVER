# Cyber Security Challenge 2015: SFTP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13F34243DC3482CD`
> Repository: ctfs/write-ups-2015
> Original path: cyber-security-challenge-2015/network-security/sftp/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/network-security/sftp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge 2015
**Difficulty:** 

## Description

Category: Network Security Points: 50 Description: One of our employees uses an SFTP server to store sensitive company files. He ensured us it’s safe. I mean… Why wouldn’t SFTP be safe? {target_ip}:10003 (login with Kermit:MissPiggy)

## Concept

Category: Network Security Points: 50 Description: One of our employees uses an SFTP server to store sensitive company files. He ensured us it’s safe. I mean… Why wouldn’t SFTP be safe? {target_ip}:10003 (login with Kermit:MissPiggy)

## Objective

Reproduce the documented solution for Cyber Security Challenge 2015: SFTP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, file

## Phases

### analysis: Write-up

Contrary to what one would expect at first sight, this SFTP server isn't a secure file server. The acronym 'SFTP' can also be used to denote the Simple File Transfer Protocol. In order to connect to the server, simply fire up netcat and connect to the server at the given port. Now, let's take a look at some of the commands we can use on this server. The most comprehensive documentation on the simple file transfer protocol can be found on its rfc page. Log in using the given credentials: List dir

```bash
nc {target_ip} 20003
+NVISO SFTP server
```

**Expected:** LIST V
+.
drwxr-xr-x   2 Kermit  Kermit     68 Feb 19 14:42 documents
LIST F
+.
documents/

### analysis: Write-up (command 2)

Contrary to what one would expect at first sight, this SFTP server isn't a secure file server. The acronym 'SFTP' can also be used to denote the Simple File Transfer Protocol. In order to connect to the server, simply fire up netcat and connect to the server at the given port. Now, let's take a look at some of the commands we can use on this server. The most comprehensive documentation on the simple file transfer protocol can be found on its rfc page. Log in using the given credentials: List dir

Documented artifact:
USER Kermit
+ Kermit ok
PASS MissPiggy
! Welcome Kermit

**Expected:** LIST V
+.
drwxr-xr-x   2 Kermit  Kermit     68 Feb 19 14:42 documents
LIST F
+.
documents/

### analysis: Write-up (command 3)

Contrary to what one would expect at first sight, this SFTP server isn't a secure file server. The acronym 'SFTP' can also be used to denote the Simple File Transfer Protocol. In order to connect to the server, simply fire up netcat and connect to the server at the given port. Now, let's take a look at some of the commands we can use on this server. The most comprehensive documentation on the simple file transfer protocol can be found on its rfc page. Log in using the given credentials: List dir

Documented artifact:
CDIR documents
! directory changed to documents
LIST V
+documents
-rw-r--r--@  1 Kermit  Kermit   201892 Feb 19 14:58 flag

**Expected:** LIST V
+.
drwxr-xr-x   2 Kermit  Kermit     68 Feb 19 14:42 documents
LIST F
+.
documents/

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `cyber-security-challenge-2015/network-security/sftp/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/network-security/sftp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
