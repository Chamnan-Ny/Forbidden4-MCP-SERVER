# John The Ripper

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1F6E53CB3443C843`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: John The Ripper.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/John%20The%20Ripper.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome John the Ripper is one of the most well known, well-loved and versatile hash cracking tools out there. It combines a fast cracking speed, with an extraordinary range of compatible hash types. This room will assume no previous knowledge, so we must first cover some basic terms and concepts before we move into practical hash cracking. What are Hashes? A hash is a way of taking a piece of data of any length and representing it in another form that is a fixed length. This masks the original value of the data. This is done by running the original data through a hashing algorithm. There are many popular hashing algorithms, such as MD4,MD5, SHA1 and NTLM. Lets try and show this with an exam

## Concept

Welcome John the Ripper is one of the most well known, well-loved and versatile hash cracking tools out there. It combines a fast cracking speed, with an extraordinary range of compatible hash types. This room will assume no previous knowledge, so we must first cover some basic terms and concepts before we move into practical hash cracking. What are Hashes? A hash is a way of taking a piece of data of any length and representing it in another form that is a fixed length. This masks the original value of the data. This is done by running the original data through a hashing algorithm. There are many popular hashing algorithms, such as MD4,MD5, SHA1 and NTLM. Lets try and show this with an exam

## Objective

Reproduce the documented solution for John The Ripper and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Cracking Basic Hashes
- Cracking Basic Hashes (command 2)
- Cracking Basic Hashes (command 3)
- Cracking Windows Authentication Hashes

## Tools

wget, python, file, john, openssl, git

## Phases

### analysis: Cracking Basic Hashes

Cracking Basic Hashes There are multiple ways to use John the Ripper to crack simple hashes, we're going to walk through a few, before moving on to cracking some ourselves. John Basic Syntax The basic syntax of John the Ripper commands is as follows. We will cover the specific options and modifiers used as we use them. john [options] [path to file] john - Invokes the John the Ripper program [path to file] - The file containing the hash you're trying to crack, if it's in the same directory you wo

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ john --list=formats | grep -iF "md5"                                      
descrypt, bsdicrypt, md5crypt, md5crypt-long, bcrypt, scrypt, LM, AFS, 
416 formats (149 dynamic formats shown as just "dynamic_n" here)
aix-ssha512, andOTP, ansible, argon2, as400-des, as400-ssha1, asa-md5, 
django-scrypt, dmd5, dmg, dominosec, dominosec8, DPAPImk, dragonfly3-32, 
mscash2, MSCHAPv2, mschapv2-naive, krb5pa-md5, mssql, mssql05, mssql12, 
net-md5, netntlmv2, netntlm, netntlm-naive, net-sha1, nk, notes, md5ns, 
Padlock, Palshop, Panama, PBKDF2-HMAC-MD4, PBKDF2-HMAC-MD5, PBKDF2-HMAC-SHA1, 
pgpwde, phpass, PHPS, PHPS2, pix-md5, PKZIP, po, postgres, PST, PuTTY, 
Raw-Blake2, Raw-Keccak, Raw-Keccak-256, Raw-MD4, Raw-MD5, Raw-MD5u, Raw-SHA1, 
solarwinds, SSH, sspr, Stribog-256, Stribog-512, STRIP, SunMD5, SybaseASE, 
Sybase-PROP, tacacs-plus, tcp-md5, telegram, tezos, Tiger, tc_aes_xts, 
HMAC-MD5, HMAC-SHA1, HM

**Expected:** ──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ cat hash1.txt       
2e728dd31fb5949bc39cac5a9f066498
                                                                                           
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ hash-identifier 2e728dd31fb5949bc39cac5a9f066498

   #########################################################################
   #     __  __                     __           ______    _____           #
   #    /\ \/\ \                   /\ \         /\__  _\  /\  _ `\         #
   #    \ \ \_\ \     __      ____ \ \ \___     \/_/\ \/  \ \ \/\ \        #
   #     \ \  _  \  /'__`\   / ,__\ \ \  _ `\      \ \ \   \ \ \ \ \       #
   #      \ \ \ \ \/\ \_\ \_/\__, `\ \ \ \ \ \      \_\ \__ \ \ \_\ \      #
   #       \ \_\ \_\ \___ \_\/\____/  \ \_\ \_\     /\_____\ \ \____/      #
   #        \/_/\/_/\/__/\/_/\/___/    \/_/\/_/     \/_____/  \/___/  v1.2 #
   #                                         
...
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ hash-identifier 1A732667F3917C0F4AA98BB13011B9090C6F8065
   ###############################################################

### analysis: Cracking Basic Hashes (command 2)

Cracking Basic Hashes There are multiple ways to use John the Ripper to crack simple hashes, we're going to walk through a few, before moving on to cracking some ourselves. John Basic Syntax The basic syntax of John the Ripper commands is as follows. We will cover the specific options and modifiers used as we use them. john [options] [path to file] john - Invokes the John the Ripper program [path to file] - The file containing the hash you're trying to crack, if it's in the same directory you wo

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ john --format=raw-md5 --wordlist=/usr/share/wordlists/rockyou.txt hash1.txt 
Using default input encoding: UTF-8
Loaded 1 password hash (Raw-MD5 [MD5 128/128 AVX 4x3])
Warning: no OpenMP support for this hash type, consider --fork=4
Press 'q' or Ctrl-C to abort, almost any other key for status
biscuit          (?)     
1g 0:00:00:00 DONE (2022-08-23 18:31) 50.00g/s 134400p/s 134400c/s 134400C/s shamrock..nugget
Use the "--show --format=Raw-MD5" options to display all of the cracked passwords reliably
Session completed.

**Expected:** ──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ cat hash1.txt       
2e728dd31fb5949bc39cac5a9f066498
                                                                                           
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ hash-identifier 2e728dd31fb5949bc39cac5a9f066498

   #########################################################################
   #     __  __                     __           ______    _____           #
   #    /\ \/\ \                   /\ \         /\__  _\  /\  _ `\         #
   #    \ \ \_\ \     __      ____ \ \ \___     \/_/\ \/  \ \ \/\ \        #
   #     \ \  _  \  /'__`\   / ,__\ \ \  _ `\      \ \ \   \ \ \ \ \       #
   #      \ \ \ \ \/\ \_\ \_/\__, `\ \ \ \ \ \      \_\ \__ \ \ \_\ \      #
   #       \ \_\ \_\ \___ \_\/\____/  \ \_\ \_\     /\_____\ \ \____/      #
   #        \/_/\/_/\/__/\/_/\/___/    \/_/\/_/     \/_____/  \/___/  v1.2 #
   #                                         
...
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ hash-identifier 1A732667F3917C0F4AA98BB13011B9090C6F8065
   ###############################################################

### analysis: Cracking Basic Hashes (command 3)

Cracking Basic Hashes There are multiple ways to use John the Ripper to crack simple hashes, we're going to walk through a few, before moving on to cracking some ourselves. John Basic Syntax The basic syntax of John the Ripper commands is as follows. We will cover the specific options and modifiers used as we use them. john [options] [path to file] john - Invokes the John the Ripper program [path to file] - The file containing the hash you're trying to crack, if it's in the same directory you wo

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ john --format=raw-SHA1 --wordlist=/usr/share/wordlists/rockyou.txt hash2.txt
Using default input encoding: UTF-8
Loaded 1 password hash (Raw-SHA1 [SHA1 128/128 AVX 4x])
Warning: no OpenMP support for this hash type, consider --fork=4
Press 'q' or Ctrl-C to abort, almost any other key for status
kangeroo         (?)     
1g 0:00:00:00 DONE (2022-08-23 18:34) 33.33g/s 3904Kp/s 3904Kc/s 3904KC/s kanon..kalvin1
Use the "--show --format=Raw-SHA1" options to display all of the cracked passwords reliably
Session completed.

**Expected:** ──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ cat hash1.txt       
2e728dd31fb5949bc39cac5a9f066498
                                                                                           
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ hash-identifier 2e728dd31fb5949bc39cac5a9f066498

   #########################################################################
   #     __  __                     __           ______    _____           #
   #    /\ \/\ \                   /\ \         /\__  _\  /\  _ `\         #
   #    \ \ \_\ \     __      ____ \ \ \___     \/_/\ \/  \ \ \/\ \        #
   #     \ \  _  \  /'__`\   / ,__\ \ \  _ `\      \ \ \   \ \ \ \ \       #
   #      \ \ \ \ \/\ \_\ \_/\__, `\ \ \ \ \ \      \_\ \__ \ \ \_\ \      #
   #       \ \_\ \_\ \___ \_\/\____/  \ \_\ \_\     /\_____\ \ \____/      #
   #        \/_/\/_/\/__/\/_/\/___/    \/_/\/_/     \/_____/  \/___/  v1.2 #
   #                                         
...
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes]
└─$ hash-identifier 1A732667F3917C0F4AA98BB13011B9090C6F8065
   ###############################################################

### analysis: Cracking Windows Authentication Hashes

Cracking Windows Hashes Now that we understand the basic syntax and usage of John the Ripper- lets move on to cracking something a little bit more difficult, something that you may even want to attempt if you're on a real Penetration Test or Red Team engagement. Authentication hashes are the hashed versions of passwords that are stored by operating systems, it is sometimes possible to crack them using the brute-force methods that we're using. To get your hands on these hashes, you must often alr

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ cat ntlm.txt           
5460C85BD858A11475115D2DD3A82333

┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ john --format=NT --wordlist=/usr/share/wordlists/rockyou.txt ntlm.txt

Using default input encoding: UTF-8
Loaded 1 password hash (NT [MD4 128/128 AVX 4x3])
Warning: no OpenMP support for this hash type, consider --fork=4
Press 'q' or Ctrl-C to abort, almost any other key for status
mushroom         (?)     
1g 0:00:00:00 DONE (2022-08-23 19:21) 33.33g/s 102400p/s 102400c/s 102400C/s lance..dangerous
Use the "--show --format=NT" options to display all of the cracked passwords reliably
Session completed.

### analysis: Cracking /etc/shadow Hashes

Cracking Hashes from /etc/shadow The /etc/shadow file is the file on Linux machines where password hashes are stored. It also stores other information, such as the date of last password change and password expiration information. It contains one entry per line for each user or user account of the system. This file is usually only accessible by the root user- so in order to get your hands on the hashes you must have sufficient privileges, but if you do- there is a chance that you will be able to

**Expected:** ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ cat etchashes.txt      
This is everything I managed to recover from the target machine before my computer crashed... See if you can crack the hash so we can at least salvage a password to try and get back in.

root:x:0:0::/root:/bin/bash (pass)
root:$6$Ha.d5nGupBm29pYr$yugXSk24ZljLTAZZagtGwpSQhb3F2DOJtnHrvk7HI2ma4GsuioHp8sm3LJiRJpKfIf7lZQ29qgtH17Q/JDpYM/:18576:::::: (shadow)

                                                                                           
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ mkdir unshadow                      
                                                                                           
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ cd unshadow            
                                                                                           
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/unshadow]
└─$ nano pass

### analysis: Single Crack Mode

Single Crack Mode So far we've been using John's wordlist mode to deal with brute forcing simple., and not so simple hashes. But John also has another mode, called Single Crack mode. In this mode, John uses only the information provided in the username, to try and work out possible passwords heuristically, by slightly changing the letters and numbers contained within the username. Word Mangling The best way to show what Single Crack mode is, and what word mangling is, is to actually go through a

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ john --single --format=raw-md5 hash7.txt  
Using default input encoding: UTF-8
Loaded 1 password hash (Raw-MD5 [MD5 128/128 AVX 4x3])
Warning: no OpenMP support for this hash type, consider --fork=4
Press 'q' or Ctrl-C to abort, almost any other key for status
Warning: Only 2 candidates buffered for the current salt, minimum 12 needed for performance.
Jok3r            (Joker)     
1g 0:00:00:00 DONE (2022-08-23 19:38) 50.00g/s 9800p/s 9800c/s 9800C/s j0ker..J0k3r
Use the "--show --format=Raw-MD5" options to display all of the cracked passwords reliably
Session completed. 
                                                                                           
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ cat hash7.txt
Joker:7bf6d9bb82bed1302f331fc6b816aada

**Expected:** show what Single Crack mode is, and what word mangling is, is to actually go through an example: If we take the username: Markus Some possible passwords could be: Markus1, Markus2, Markus3 (etc.

### analysis: Cracking Password Protected Zip Files

Cracking a Password Protected Zip File Yes! You read that right. We can use John to crack the password on password protected Zip files. Again, we're going to be using a separate part of the john suite of tools to convert the zip file into a format that John will understand, but for all intents and purposes, we're going to be using the syntax that you're already pretty familiar with by now. Zip2John Similarly to the unshadow tool that we used previously, we're going to be using the zip2john tool

**Expected:** ──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ ls
etchashes.txt  first_task_hashes  hash7.txt  ntlm.txt  secure.zip  unshadow
                                                                                           
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ zip2john secure.zip > zip_hash.txt       
ver 1.0 efh 5455 efh 7875 secure.zip/zippy/flag.txt PKZIP Encr: 2b chk, TS_chk, cmplen=38, decmplen=26, crc=849AB5A6 ts=B689 cs=b689 type=0
                                                                                           
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ john --wordlist=/usr/share/wordlists/rockyou.txt zip_hash.txt             
Using default input encoding: UTF-8
Loaded 1 password hash (PKZIP [32/64])
Will run 4 OpenMP threads
Press 'q' or Ctrl-C to abort, almost any other key for status
pass123          (secure.zip/zippy/flag.txt)     
1g 0:00:00:00 DONE (2022-08-24 00:57) 50.00g/s 409600p/s 409600c/s 409600C/s 123456..whitetiger
Use the "-

### analysis: Cracking Password Protected RAR Archives

Cracking a Password Protected RAR Archive We can use a similar process to the one we used in the last task to obtain the password for rar archives. If you aren't familiar, rar archives are compressed files created by the Winrar archive manager. Just like zip files they compress a wide variety of folders and files. Rar2John Almost identical to the zip2john tool that we just used, we're going to use the rar2john tool to convert the rar file into a hash format that John is able to understand. The b

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ rar2john secure.rar > rar_hash.txt
                                                                                          
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ john --wordlist=/usr/share/wordlists/rockyou.txt rar_hash.txt
Using default input encoding: UTF-8
Loaded 1 password hash (RAR5 [PBKDF2-SHA256 128/128 AVX 4x])
Cost 1 (iteration count) is 32768 for all loaded hashes
Will run 4 OpenMP threads
Press 'q' or Ctrl-C to abort, almost any other key for status
password         (secure.rar)     
1g 0:00:00:00 DONE (2022-08-24 10:00) 3.703g/s 237.0p/s 237.0c/s 237.0C/s 123456..charlie
Use the "--show" option to display all of the cracked passwords reliably
Session completed. 

┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ unrar x secure.rar 

UNRAR 6.11 freeware      Copyright (c) 1993-2022 Alexander Roshal

Enter password (will not be echoed) for secure.rar: 

Extracting from secure.ra

**Expected:** output file] rar2john - Invokes the rar2john tool [rar file] - The path to the rar file you wish to get the hash of This is the output director, we're using this to send the output from this file to the.

### analysis: Cracking Password Protected RAR Archives (command 2)

Cracking a Password Protected RAR Archive We can use a similar process to the one we used in the last task to obtain the password for rar archives. If you aren't familiar, rar archives are compressed files created by the Winrar archive manager. Just like zip files they compress a wide variety of folders and files. Rar2John Almost identical to the zip2john tool that we just used, we're going to use the rar2john tool to convert the rar file into a hash format that John is able to understand. The b

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ ls
etchashes.txt      flag.txt   ntlm.txt      secure.rar  unshadow      zippy
first_task_hashes  hash7.txt  rar_hash.txt  secure.zip  zip_hash.txt
                                                                                          
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ cat flag.txt           
<REDACTED_FLAG>

**Expected:** output file] rar2john - Invokes the rar2john tool [rar file] - The path to the rar file you wish to get the hash of This is the output director, we're using this to send the output from this file to the.

### analysis: Cracking SSH Keys with John

Cracking SSH Key Passwords Okay, okay I hear you, no more file archives! Fine! Let's explore one more use of John that comes up semi-frequently in CTF challenges. Using John to crack the SSH private key password of id_rsa files. Unless configured otherwise, you authenticate your SSH login using a password. However, you can configure key-based authentication, which lets you use your private key, id_rsa, as an authentication key to login to a remote machine over SSH. However, doing so will often r

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ ssh2john idrsa.id_rsa > id_rsa_hash.txt
                                                                                          
┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon]
└─$ john --wordlist=/usr/share/wordlists/rockyou.txt id_rsa_hash.txt 
Using default input encoding: UTF-8
Loaded 1 password hash (SSH, SSH private key [RSA/DSA/EC/OPENSSH 32/64])
Cost 1 (KDF/cipher [0=MD5/AES 1=MD5/3DES 2=Bcrypt/AES]) is 0 for all loaded hashes
Cost 2 (iteration count) is 1 for all loaded hashes
Will run 4 OpenMP threads
Press 'q' or Ctrl-C to abort, almost any other key for status
mango            (idrsa.id_rsa)     
1g 0:00:00:00 DONE (2022-08-24 10:13) 50.00g/s 216000p/s 216000c/s 216000C/s mango..doodles
Use the "--show" option to display all of the cracked passwords reliably
Session completed.

**Expected:** output file] ssh2john - Invokes the ssh2john tool [id_rsa private key file] - The path to the id_rsa file you wish to get the hash of This is the output director, we're using this to send the output from this file to the.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `John The Ripper.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/John%20The%20Ripper.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
