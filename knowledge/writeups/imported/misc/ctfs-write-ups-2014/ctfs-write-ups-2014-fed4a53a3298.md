# SECCON CTF 2014: Get from curious “FTP” server

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3871BF1DED3CE8BB`
> Repository: ctfs/write-ups-2014
> Original path: seccon-ctf-2014/get-from-curious-ftp-server/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/get-from-curious-ftp-server/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Seccon CTF 2014
**Difficulty:** 

## Description

Let’s try using nc instead so we can send raw FTP commands more easily: The STAT command can be used with a parameter in which case it’s similar to the LIST command. Now that we know the file name, let’s request it: The flag is <REDACTED_FLAG>.

## Concept

Let’s try using nc instead so we can send raw FTP commands more easily: The STAT command can be used with a parameter in which case it’s similar to the LIST command. Now that we know the file name, let’s request it: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for SECCON CTF 2014: Get from curious “FTP” server and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl, netcat, file

## Phases

### analysis: Write-up

Let’s try using nc instead so we can send raw FTP commands more easily: The STAT command can be used with a parameter in which case it’s similar to the LIST command. Now that we know the file name, let’s request it: The flag is <REDACTED_FLAG>.

```bash
ftp ftpsv.quals.seccon.jp
Connected to ftpsv.quals.seccon.jp.
220 (vsFTPd 2.3.5(SECCON Custom))
Name (ftpsv.quals.seccon.jp:mathias): anonymous
ano331 Please specify the password.
Password:
230 Login successful.
Remote system type is UNIX.
Using binary mode to transfer files.
ftp> ls
229 Entering Extended Passive Mode (|||6816|).
502 LIST not implemented.
ftp>
```

### analysis: Write-up (command 2)

Let’s try using nc instead so we can send raw FTP commands more easily: The STAT command can be used with a parameter in which case it’s similar to the LIST command. Now that we know the file name, let’s request it: The flag is <REDACTED_FLAG>.

```bash
nc ftpsv.quals.seccon.jp 21
220 (vsFTPd 2.3.5(SECCON Custom))
USER anonymous
331 Please specify the password.
PASS anonymous
230 Login successful.
LIST
502 LIST not implemented.
STAT .
213-Status follows:
drwxr-xr-x    2 0        107          4096 Nov 29 04:43 .
drwxr-xr-x    2 0        107          4096 Nov 29 04:43 ..
-rw-r--r--    1 0        0              38 Nov 29 04:43 key_is_in_this_file_afjoirefjort94dv7u.txt
213 End of status
^C
```

### analysis: Write-up (command 3)

Let’s try using nc instead so we can send raw FTP commands more easily: The STAT command can be used with a parameter in which case it’s similar to the LIST command. Now that we know the file name, let’s request it: The flag is <REDACTED_FLAG>.

```bash
curl 'ftp://ftpsv.quals.seccon.jp/key_is_in_this_file_afjoirefjort94dv7u.txt'
<REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `seccon-ctf-2014/get-from-curious-ftp-server/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/get-from-curious-ftp-server/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
