---
id: challenge-john-the-ripper-cc5028
name: John The Ripper
description: Welcome John the Ripper is one of the most well known, well-loved and versatile hash cracking tools out there. It combines a fast cracking speed, with an extraordinary range of compatible hash types. This room will assume no previous knowledge, so we must first cover some basic terms and concepts before we move into practical hash cracking. What are Hashes? A hash is a way of taking a piece of data of any length and representing it in another form that is a fixed length. This masks the original value of the data. This is done by running the original data through a hashing algorithm. There are 
category: crypto
triggers: [john the ripper, rsa, unknown, john, ripper]
tools: [wget, python, file, john, openssl, git]
artifacts: [.txt, .rar, .zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-c11a6ba7ded0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# John The Ripper

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-c11a6ba7ded0.json` (`TECH-1F6E53CB3443C843`)
**Source validation:** `imported`

## When to use

- John The Ripper
- rsa
- Unknown

## Steps

### 1. Cracking Basic Hashes

Cracking Basic Hashes There are multiple ways to use John the Ripper to crack simple hashes, we're going to walk through a few, before moving on to cracking some ourselves. John Basic Syntax The basic syntax of John the Ripper commands is as follows. We will cover the specific options and modifiers used as we use them. john [options] [path to file] john - Invokes the John the Ripper program [path to file] - The file containing the hash you're trying to crack, if it's in the same directory you wo Documented artifact: ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes] └─$ john --list=formats | grep -iF "md5" descrypt, bsdicrypt, md5crypt, md5crypt-long, bcrypt, scrypt, LM, AFS, 416 formats (149 dynamic formats shown as just "dynamic_n" here) aix-ssha512, andOTP, ansible, argon2, as400-des, as400-ssha1, asa-md5, django-scrypt, dmd5, dmg, dominosec, dominosec8, DPAPImk, dragonfly3-32, mscash2, MSCHAPv2, mschapv2-naive, krb5pa-md5, mssql, mssql05, mssql12, net-md5, netntlmv

**Expected:** ──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes] └─$ cat hash1.txt 2e728dd31fb5949bc39cac5a9f066498 ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes] └─$ hash-identifier 2e728dd31fb5949bc39cac5a9f066498 ######################################################################### # __ __ __ ______ _____ # # /\ \/\ \ /\ \ /\__ _\ /\ _ `\ # # \ \ \_\ \ __ ____ \ \ \___ \/_/\ \/ \ \ \/\ \ # # \ \ _ \ /'__`\ / ,__\ \ \ _ `\ \ \ \ \ \ \ \ \ # # \ \ \ \ \/\ \_\ \_/\__, 

### 2. Cracking Basic Hashes (command 2)

Cracking Basic Hashes There are multiple ways to use John the Ripper to crack simple hashes, we're going to walk through a few, before moving on to cracking some ourselves. John Basic Syntax The basic syntax of John the Ripper commands is as follows. We will cover the specific options and modifiers used as we use them. john [options] [path to file] john - Invokes the John the Ripper program [path to file] - The file containing the hash you're trying to crack, if it's in the same directory you wo Documented artifact: ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes] └─$ john --format=raw-md5 --wordlist=/usr/share/wordlists/rockyou.txt hash1.txt Using default input encoding: UTF-8 Loaded 1 password hash (Raw-MD5 [MD5 128/128 AVX 4x3]) Warning: no OpenMP support for this hash type, consider --fork=4 Press 'q' or Ctrl-C to abort, almost any other key for status biscuit (?) 1g 0:00:00:00 DONE (2022-08-23 18:31) 50.00g/s 134400p/s 134400c/s 134400C/s shamrock..nugget Use th

**Expected:** ──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes] └─$ cat hash1.txt 2e728dd31fb5949bc39cac5a9f066498 ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes] └─$ hash-identifier 2e728dd31fb5949bc39cac5a9f066498 ######################################################################### # __ __ __ ______ _____ # # /\ \/\ \ /\ \ /\__ _\ /\ _ `\ # # \ \ \_\ \ __ ____ \ \ \___ \/_/\ \/ \ \ \/\ \ # # \ \ _ \ /'__`\ / ,__\ \ \ _ `\ \ \ \ \ \ \ \ \ # # \ \ \ \ \/\ \_\ \_/\__, 

### 3. Cracking Basic Hashes (command 3)

Cracking Basic Hashes There are multiple ways to use John the Ripper to crack simple hashes, we're going to walk through a few, before moving on to cracking some ourselves. John Basic Syntax The basic syntax of John the Ripper commands is as follows. We will cover the specific options and modifiers used as we use them. john [options] [path to file] john - Invokes the John the Ripper program [path to file] - The file containing the hash you're trying to crack, if it's in the same directory you wo Documented artifact: ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes] └─$ john --format=raw-SHA1 --wordlist=/usr/share/wordlists/rockyou.txt hash2.txt Using default input encoding: UTF-8 Loaded 1 password hash (Raw-SHA1 [SHA1 128/128 AVX 4x]) Warning: no OpenMP support for this hash type, consider --fork=4 Press 'q' or Ctrl-C to abort, almost any other key for status kangeroo (?) 1g 0:00:00:00 DONE (2022-08-23 18:34) 33.33g/s 3904Kp/s 3904Kc/s 3904KC/s kanon..kalvin1 Use the 

**Expected:** ──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes] └─$ cat hash1.txt 2e728dd31fb5949bc39cac5a9f066498 ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon/first_task_hashes] └─$ hash-identifier 2e728dd31fb5949bc39cac5a9f066498 ######################################################################### # __ __ __ ______ _____ # # /\ \/\ \ /\ \ /\__ _\ /\ _ `\ # # \ \ \_\ \ __ ____ \ \ \___ \/_/\ \/ \ \ \/\ \ # # \ \ _ \ /'__`\ / ,__\ \ \ _ `\ \ \ \ \ \ \ \ \ # # \ \ \ \ \/\ \_\ \_/\__, 

### 4. Cracking Windows Authentication Hashes

Cracking Windows Hashes Now that we understand the basic syntax and usage of John the Ripper- lets move on to cracking something a little bit more difficult, something that you may even want to attempt if you're on a real Penetration Test or Red Team engagement. Authentication hashes are the hashed versions of passwords that are stored by operating systems, it is sometimes possible to crack them using the brute-force methods that we're using. To get your hands on these hashes, you must often alr Documented artifact: ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ cat ntlm.txt 5460C85BD858A11475115D2DD3A82333 ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ john --format=NT --wordlist=/usr/share/wordlists/rockyou.txt ntlm.txt Using default input encoding: UTF-8 Loaded 1 password hash (NT [MD4 128/128 AVX 4x3]) Warning: no OpenMP support for this hash type, consider --fork=4 Press 'q' or Ctrl-C to abort, almost any other key for status mushroom (?) 1g 0:00:00:00 DONE (2022-08-

### 5. Cracking /etc/shadow Hashes

Cracking Hashes from /etc/shadow The /etc/shadow file is the file on Linux machines where password hashes are stored. It also stores other information, such as the date of last password change and password expiration information. It contains one entry per line for each user or user account of the system. This file is usually only accessible by the root user- so in order to get your hands on the hashes you must have sufficient privileges, but if you do- there is a chance that you will be able to

**Expected:** ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ cat etchashes.txt This is everything I managed to recover from the target machine before my computer crashed... See if you can crack the hash so we can at least salvage a password to try and get back in. root:x:0:0::/root:/bin/bash (pass) root:$6$Ha.d5nGupBm29pYr$yugXSk24ZljLTAZZagtGwpSQhb3F2DOJtnHrvk7HI2ma4GsuioHp8sm3LJiRJpKfIf7lZQ29qgtH17Q/JDpYM/:18576:::::: (shadow) ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ mkdir unshadow ┌──(k

### 6. Single Crack Mode

Single Crack Mode So far we've been using John's wordlist mode to deal with brute forcing simple., and not so simple hashes. But John also has another mode, called Single Crack mode. In this mode, John uses only the information provided in the username, to try and work out possible passwords heuristically, by slightly changing the letters and numbers contained within the username. Word Mangling The best way to show what Single Crack mode is, and what word mangling is, is to actually go through a Documented artifact: ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ john --single --format=raw-md5 hash7.txt Using default input encoding: UTF-8 Loaded 1 password hash (Raw-MD5 [MD5 128/128 AVX 4x3]) Warning: no OpenMP support for this hash type, consider --fork=4 Press 'q' or Ctrl-C to abort, almost any other key for status Warning: Only 2 candidates buffered for the current salt, minimum 12 needed for performance. Jok3r (Joker) 1g 0:00:00:00 DONE (2022-08-23 19:38) 50.00g/s 9800p/s 980

**Expected:** show what Single Crack mode is, and what word mangling is, is to actually go through an example: If we take the username: Markus Some possible passwords could be: Markus1, Markus2, Markus3 (etc.

### 7. Cracking Password Protected Zip Files

Cracking a Password Protected Zip File Yes! You read that right. We can use John to crack the password on password protected Zip files. Again, we're going to be using a separate part of the john suite of tools to convert the zip file into a format that John will understand, but for all intents and purposes, we're going to be using the syntax that you're already pretty familiar with by now. Zip2John Similarly to the unshadow tool that we used previously, we're going to be using the zip2john tool

**Expected:** ──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ ls etchashes.txt first_task_hashes hash7.txt ntlm.txt secure.zip unshadow ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ zip2john secure.zip > zip_hash.txt ver 1.0 efh 5455 efh 7875 secure.zip/zippy/flag.txt PKZIP Encr: 2b chk, TS_chk, cmplen=38, decmplen=26, crc=849AB5A6 ts=B689 cs=b689 type=0 ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ john --wordlist=/usr/share/wordlists/rockyou.txt zip_hash.txt Using default input encoding

### 8. Cracking Password Protected RAR Archives

Cracking a Password Protected RAR Archive We can use a similar process to the one we used in the last task to obtain the password for rar archives. If you aren't familiar, rar archives are compressed files created by the Winrar archive manager. Just like zip files they compress a wide variety of folders and files. Rar2John Almost identical to the zip2john tool that we just used, we're going to use the rar2john tool to convert the rar file into a hash format that John is able to understand. The b Documented artifact: ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ rar2john secure.rar > rar_hash.txt ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ john --wordlist=/usr/share/wordlists/rockyou.txt rar_hash.txt Using default input encoding: UTF-8 Loaded 1 password hash (RAR5 [PBKDF2-SHA256 128/128 AVX 4x]) Cost 1 (iteration count) is 32768 for all loaded hashes Will run 4 OpenMP threads Press 'q' or Ctrl-C to abort, almost any other key for status password (secure.rar) 1g 0:00:00

**Expected:** output file] rar2john - Invokes the rar2john tool [rar file] - The path to the rar file you wish to get the hash of This is the output director, we're using this to send the output from this file to the.

### 9. Cracking Password Protected RAR Archives (command 2)

Cracking a Password Protected RAR Archive We can use a similar process to the one we used in the last task to obtain the password for rar archives. If you aren't familiar, rar archives are compressed files created by the Winrar archive manager. Just like zip files they compress a wide variety of folders and files. Rar2John Almost identical to the zip2john tool that we just used, we're going to use the rar2john tool to convert the rar file into a hash format that John is able to understand. The b Documented artifact: ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ ls etchashes.txt flag.txt ntlm.txt secure.rar unshadow zippy first_task_hashes hash7.txt rar_hash.txt secure.zip zip_hash.txt ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ cat flag.txt <REDACTED_FLAG>

**Expected:** output file] rar2john - Invokes the rar2john tool [rar file] - The path to the rar file you wish to get the hash of This is the output director, we're using this to send the output from this file to the.

### 10. Cracking SSH Keys with John

Cracking SSH Key Passwords Okay, okay I hear you, no more file archives! Fine! Let's explore one more use of John that comes up semi-frequently in CTF challenges. Using John to crack the SSH private key password of id_rsa files. Unless configured otherwise, you authenticate your SSH login using a password. However, you can configure key-based authentication, which lets you use your private key, id_rsa, as an authentication key to login to a remote machine over SSH. However, doing so will often r Documented artifact: ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ ssh2john idrsa.id_rsa > id_rsa_hash.txt ┌──(kali㉿kali)-[~/Downloads/learning_crypto/jhon] └─$ john --wordlist=/usr/share/wordlists/rockyou.txt id_rsa_hash.txt Using default input encoding: UTF-8 Loaded 1 password hash (SSH, SSH private key [RSA/DSA/EC/OPENSSH 32/64]) Cost 1 (KDF/cipher [0=MD5/AES 1=MD5/3DES 2=Bcrypt/AES]) is 0 for all loaded hashes Cost 2 (iteration count) is 1 for all loaded hashes Will run 4 OpenMP thr

**Expected:** output file] ssh2john - Invokes the ssh2john tool [id_rsa private key file] - The path to the id_rsa file you wish to get the hash of This is the output director, we're using this to send the output from this file to the.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
