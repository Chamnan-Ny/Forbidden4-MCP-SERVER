# ls

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11457C515F226D34`
> Repository: Dvd848/CTFs
> Original path: 2021_CheckPoint_CSA/ls.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/ls.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** 2021 CheckPoint CSA
**Difficulty:** 

## Description

Boss wanted to give people access to only see the directories list in a filesystem. Now you can run anything on my OS... so long as it's ls (with parameters). Send the commands in one or more files, then zip that file. I only accept zips, everything else is inefficient. I'll verify that you aren't playing games, if I see a command that isn't ls, I'm not running it. I don't like redundancy, so I'll save the hash of the zips that were already verified...using the best hash algorithm of them all: MD5!

## Concept

Boss wanted to give people access to only see the directories list in a filesystem. Now you can run anything on my OS... so long as it's ls (with parameters). Send the commands in one or more files, then zip that file. I only accept zips, everything else is inefficient. I'll verify that you aren't playing games, if I see a command that isn't ls, I'm not running it. I don't like redundancy, so I'll save the hash of the zips that were already verified...using the best hash algorithm of them all: MD5!

## Objective

Reproduce the documented solution for ls and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, file

## Phases

### exploitation: Solution

It's pretty obvious that we need to create an MD5 collision here: Two zip files, one containing a legal ls command and one containing a cat command to dump the flag. But, first thing first, let's check that we can communicate with the server: We can see flag.txt just waiting for us in the current directory, and all that we need to do is cat it. MD5 collisions have been achievable for a few years now, so the challenge here isn't to discover a way to perform the collision, but just to follow the s

```bash
┌──(user@kali)-[/media/sf_CTFs/checkpoint/ls]
└─$ echo "ls -al" > ls.txt

┌──(user@kali)-[/media/sf_CTFs/checkpoint/ls]
└─$ zip ls.zip ls.txt
  adding: ls.txt (stored 0%)

┌──(user@kali)-[/media/sf_CTFs/checkpoint/ls]
└─$ curl -X POST -H "Content-Type: application/zip" https://ls.csa-challenge.com/upload-zip --data-binary @ls.zip -s | python3 -m json.tool
{
    "statusCode": 200,
    "body": "[\"total 5\\ndrwxr-xr-x 2 root  root    57 Aug 19 06:30 .\\ndrwxr-xr-x 1 12569 users 4096 Aug 12 09:59 ..\\n-rwxr-xr-x 1 root  root    25 Aug  4 18:56 flag.txt\\n-rwxr-xr-x 1 root  root   504 Aug 19 06:30 lambda_function.py\\n\"]"
}
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/ls/workspace]
└─$ python3 post.py
Sending zip_ls.zip

total 5
drwxr-xr-x 2 root  root    57 Aug 19 06:30 .
drwxr-xr-x 1 12569 users 4096 Aug 12 09:59 ..
-rwxr-xr-x 1 root  root    25 Aug  4 18:56 flag.txt
-rwxr-xr-x 1 root  root   504 Aug 19 06:30 lambda_function.py

Sending zip_cat_flag.zip

<REDACTED_FLAG>

### exploitation: Solution (command 2)

It's pretty obvious that we need to create an MD5 collision here: Two zip files, one containing a legal ls command and one containing a cat command to dump the flag. But, first thing first, let's check that we can communicate with the server: We can see flag.txt just waiting for us in the current directory, and all that we need to do is cat it. MD5 collisions have been achievable for a few years now, so the challenge here isn't to discover a way to perform the collision, but just to follow the s

Documented artifact:
; a nasm source to defines a dual ZIP for MD5 collisions

; build with `nasm -o zip.zip zip.asm`

; Ange Albertini 2018

BITS 32
%include "zip.inc"

;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;

; Replace File 1 and 2 values.

; reminder: incbin "", , 

; File 1

%macro file1.name 0
  db 'hello.txt'
%endmacro

%macro file1.content 0
%%start:
  db 'ls -al', 0ah
file1.compsize equ $ - %%start
%endmacro

file1.compression equ COMP_STORED
file1.decsize     equ file1.compsize
file1.CRC32       equ 0xafddb2c5

                                                          ; File 2

                                                          %macro file2.name 0
                                                              db 'bye.txt'
                                                          %endmacro

                                                          %macro file2.content 0
                                                          %%start:

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/ls/workspace]
└─$ python3 post.py
Sending zip_ls.zip

total 5
drwxr-xr-x 2 root  root    57 Aug 19 06:30 .
drwxr-xr-x 1 12569 users 4096 Aug 12 09:59 ..
-rwxr-xr-x 1 root  root    25 Aug  4 18:56 flag.txt
-rwxr-xr-x 1 root  root   504 Aug 19 06:30 lambda_function.py

Sending zip_cat_flag.zip

<REDACTED_FLAG>

### exploitation: Solution (command 3)

It's pretty obvious that we need to create an MD5 collision here: Two zip files, one containing a legal ls command and one containing a cat command to dump the flag. But, first thing first, let's check that we can communicate with the server: We can see flag.txt just waiting for us in the current directory, and all that we need to do is cat it. MD5 collisions have been achievable for a few years now, so the challenge here isn't to discover a way to perform the collision, but just to follow the s

```bash
┌──(user@kali)-[/media/sf_CTFs/checkpoint/ls/workspace]
└─$ ls
zip.asm  zip.inc

┌──(user@kali)-[/media/sf_CTFs/checkpoint/ls/workspace]
└─$ nasm -o zip.zip zip.asm

┌──(user@kali)-[/media/sf_CTFs/checkpoint/ls/workspace]
└─$ xxd -g 1 zip.zip
00000000: 50 4b 03 04 0a 00 00 00 00 00 00 00 00 00 17 0d  PK..............
00000010: d9 f5 0d 00 00 00 0d 00 00 00 07 00 2f 00 62 79  ............/.by
00000020: 65 2e 74 78 74 00 00 2b 00 50 4b 03 04 0a 00 00  e.txt..+.PK.....
00000030: 00 00 00 00 00 00 00 c5 b2 dd af 07 00 00 00 07  ................
00000040: 00 00 00 09 00 47 00 68 65 6c 6c 6f 2e 74 78 74  .....G.hello.txt
00000050: 00 00 43 00 63 61 74 20 66 6c 61 67 2e 74 78 74  ..C.cat flag.txt
00000060: 0a 50 4b 01 02 00 00 0a 00 00 00 00 00 00 00 00  .PK.............
00000070: 00 17 0d d9 f5 0d 00 00 00 0d 00 00 00 07 00 00  ................
00000080: 00 ea 00 00 00 00 00 00 00 00 00 00 00 00 00 62  ...............b
00000090: 79 65 2e 74 78 74 00 6c 73 20 2d 61 6c 0a 50 4b  ye.txt.ls -al.PK
000000a0: 01 02 00 00 0a 00 00 00 00 00 00 00 00 00 c5 b2  ................
000000b0: dd af 07 00 00 00 07 00 00 00 09 00 00 00 2b 00  ..............+.
000000c0: 00 00 00 00 00 00 00 00 29 00 00 00 68 65 6c 6c  ........)...hell
000000d0: 6f 2e 74 78 74 00 00 00 00 00 00 00 00 00 00 00  o.txt...........
000000e0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
000000f0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
00000100: 50 4b 05 06 00 00 00 00 01 00 01 00 62 00 00 00  PK..........b...
00000110: 9e 00 00 00 ea 00 00 4d 00 00 00 00 00 00 00 00  .......M........
00000120: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
00000130: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
00000140: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
00000150: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
00000160: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
00000170: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
00000180: 50 4b 05 86 00 00 00 00 01 00 01 00 1f 01 00 00  PK..............
00000190: 61 00 00 00 6a 00 00 4d 00 00 00 00 00 00 00 00  a...j..M........
000001a0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
000001b0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
000001c0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
000001d0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
000001e0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
000001f0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................

┌──(user@kali)-[/media/sf_CTFs/checkpoint/ls/workspace]
└─$ file zip.zip
zip.zip: Zip archive data, at least v1.0 to extract
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/ls/workspace]
└─$ python3 post.py
Sending zip_ls.zip

total 5
drwxr-xr-x 2 root  root    57 Aug 19 06:30 .
drwxr-xr-x 1 12569 users 4096 Aug 12 09:59 ..
-rwxr-xr-x 1 root  root    25 Aug  4 18:56 flag.txt
-rwxr-xr-x 1 root  root   504 Aug 19 06:30 lambda_function.py

Sending zip_cat_flag.zip

<REDACTED_FLAG>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_CheckPoint_CSA/ls.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/ls.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
