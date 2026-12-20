# Hardening Basics Part 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1BA82860E834A357`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Hardening Basics Part 2.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Hardening%20Basics%20Part%202.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Introduction Welcome to Part 2 of Hardening Basics! While this room can be enjoyed on its own, it is meant to be done in conjunction with Part 1. If you have not done Part 1 yet, I highly recommend you do so. In this room, we will cover the following: SSH and Encryption (Chapter 3) Mandatory Access Control (Chapter 4) This was mentioned in Part 1 but in case you did not do that room: There are no questions related to performing tasks on a virtual machine. However, I have provided a semi-configured Ubuntu 18.04 environment for you to play around with while you go through the different tasks. Things that have been configured at a basic level will be: Users PAM Permissions Passwords And that's

## Concept

Introduction Welcome to Part 2 of Hardening Basics! While this room can be enjoyed on its own, it is meant to be done in conjunction with Part 1. If you have not done Part 1 yet, I highly recommend you do so. In this room, we will cover the following: SSH and Encryption (Chapter 3) Mandatory Access Control (Chapter 4) This was mentioned in Part 1 but in case you did not do that room: There are no questions related to performing tasks on a virtual machine. However, I have provided a semi-configured Ubuntu 18.04 environment for you to play around with while you go through the different tasks. Things that have been configured at a basic level will be: Users PAM Permissions Passwords And that's

## Objective

Reproduce the documented solution for Hardening Basics Part 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ~~~~~ Chapter 3 Quiz ~~~~~
- ~~~~~ Chapter 3 Quiz ~~~~~ (command 2)
- ~~~~~ Chapter 3 Quiz ~~~~~ (command 3)
- GNU Privacy Guard

## Tools

file

## Phases

### analysis: ~~~~~ Chapter 3 Quiz ~~~~~

Summary I hope you're continuing to learn something new with each chapter. Even if some of this is re-hashing old concepts, maybe there has been some things you've forgotten. We've gone through GPG and encryption, creating SSH keys, and some methods to harden SSH further. Now it's time to complete a little skills check and see how well you understand the material. Which SSH Protocol version is the most secure? 2* This is a random, arbitrary number, used as the session key, that is used to encryp

Documented artifact:
┌──(kali㉿kali)-[~]
└─$ gpg --gen-key                                     
gpg (GnuPG) 2.2.39; Copyright (C) 2022 g10 Code GmbH
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.

Note: Use "gpg --full-generate-key" for a full featured key generation dialog.

GnuPG needs to construct a user ID to identify your key.

Real name:

### analysis: ~~~~~ Chapter 3 Quiz ~~~~~ (command 2)

Summary I hope you're continuing to learn something new with each chapter. Even if some of this is re-hashing old concepts, maybe there has been some things you've forgotten. We've gone through GPG and encryption, creating SSH keys, and some methods to harden SSH further. Now it's time to complete a little skills check and see how well you understand the material. Which SSH Protocol version is the most secure? 2* This is a random, arbitrary number, used as the session key, that is used to encryp

Documented artifact:
┌──(kali㉿kali)-[~]
└─$ gpg -h                                                      
gpg (GnuPG) 2.2.39
libgcrypt 1.10.1
Copyright (C) 2022 g10 Code GmbH
License GNU GPL-3.0-or-later 
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.

Home: /home/kali/.gnupg
Supported algorithms:
Pubkey: RSA, ELG, DSA, ECDH, ECDSA, EDDSA
Cipher: IDEA, 3DES, CAST5, BLOWFISH, AES, AES192, AES256, TWOFISH,
        CAMELLIA128, CAMELLIA192, CAMELLIA256
Hash: SHA1, RIPEMD160, SHA256, SHA384, SHA512, SHA224
Compression: Uncompressed, ZIP, ZLIB, BZIP2

Syntax: gpg [options] [files]
Sign, check, encrypt or decrypt
Default operation depends on the input data

Commands:
 
 -s, --sign                         make a signature
     --clear-sign                   make a clear text signature
 -b, --detach-sign                  make a detached signature
 -e, --encrypt                      encrypt data
 -c, --symmetric

### analysis: ~~~~~ Chapter 3 Quiz ~~~~~ (command 3)

Summary I hope you're continuing to learn something new with each chapter. Even if some of this is re-hashing old concepts, maybe there has been some things you've forgotten. We've gone through GPG and encryption, creating SSH keys, and some methods to harden SSH further. Now it's time to complete a little skills check and see how well you understand the material. Which SSH Protocol version is the most secure? 2* This is a random, arbitrary number, used as the session key, that is used to encryp

Documented artifact:
┌──(kali㉿kali)-[~]
└─$ ssh-keygen -t rsa       
Generating public/private rsa key pair.
Enter file in which to save the key (/home/kali/.ssh/id_rsa)

### analysis: GNU Privacy Guard

GNU Privacy Guard To understand what GNU Privacy Guard (GPG) is and does, we need to start with the original encryption system it's based off of; Pretty Good Privacy. Overview of Pretty Good Privacy Pretty Good Privacy (PGP) is used widely to encrypt and decrypt email by using asymmetrical and symmetrical systems. When you first send your email, it is encrypted with your own public key, as well as a session key, which is a one-time use random number called a nonce. The session key is then encryp

**Expected:** ┌──(kali㉿kali)-[~]
└─$ gpg --gen-key
gpg (GnuPG) 2.2.39; Copyright (C) 2022 g10 Code GmbH
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.

Note: Use "gpg --full-generate-key" for a full featured key generation dialog.

GnuPG needs to construct a user ID to identify your key.

Real name: witty
Email address: witty@email.com
You selected this USER-ID:
    "witty "

Change (N)ame, (E)mail, or (O)kay/(Q)uit? O
We need to generate a lot of random bytes. It is a good idea to perform
some other action (type on the keyboard, move the mouse, utilize the
disks) during the prime generation; this gives the random number
generator a better chance to gain enough entropy.
We need to generate a lot of random bytes. It is a good idea to perform
some other action (type on the keyboard, move the mouse, utilize the
disks) during the prime generation; this gives the random number
generator a better chance to gain enou

### analysis: Encrypting Your Files

Encrypting Your Files with GPG Symmetric Symmetric encryption works by using only one key to encrypt and decrypt. In our case here, you'll see that we encrypt a text file with a passphrase and then anyone that wants to decrypt and read that file must know the passphrase. What if we have a secret file that we don't want anyone with prying eyes to just be able to read? We can encrypt it! We do so with gpg -c . This will prompt the user to enter a passphrase to protect the file. Note* This is not t

Documented artifact:
┌──(kali㉿kali)-[~]
└─$ gpg -d top.txt.gpg
gpg: AES256.CFB encrypted data
gpg: encrypted with 1 passphrase
gpg top :)

**Expected:** ┌──(kali㉿kali)-[~]
└─$ gpg -e anonymous.txt 
You did not specify a user ID. (you may use "-r")

Current recipients:

Enter the user ID.  End with an empty line: witty

Current recipients:
rsa3072/466E734D80B976F9 2022-10-23 "witty "

Enter the user ID.  End with an empty line: stuxnet
gpg: 61E104A66184FBCC: There is no assurance this key belongs to the named user

sub  elg1024/61E104A66184FBCC 2020-03-11 tryhackme 
 Primary key fingerprint: 14B3 794D 5554 349A 715C  DBA0 8F3D A3DE C670 7170
      Subkey fingerprint: 8801 18AB 8F71 8E51 95BC  AD41 61E1 04A6 6184 FBCC

It is NOT certain that the key belongs to the person named
in the user ID.  If you *really* know what you are doing,
you may answer the next question with yes.

Use this key anyway? (y/N) y

Current recipients:
elg1024/61E104A66184FBCC 2020-03-11 "tryhackme "
rsa3072/466E734D80B976F9 2022-10-23 "witty "

Enter the user ID.  End with an empty li
...
┌──(kali㉿kali)-[~]
└─$ gpg --gen-key                    
gpg (GnuPG) 2.2.39; Copyright (C) 2022 g10 Code GmbH
This is free software: you are free to change and redistribute it.
There is NO WARRAN

### analysis: Encrypting Your Files (command 2)

Encrypting Your Files with GPG Symmetric Symmetric encryption works by using only one key to encrypt and decrypt. In our case here, you'll see that we encrypt a text file with a passphrase and then anyone that wants to decrypt and read that file must know the passphrase. What if we have a secret file that we don't want anyone with prying eyes to just be able to read? We can encrypt it! We do so with gpg -c . This will prompt the user to enter a passphrase to protect the file. Note* This is not t

Documented artifact:
┌──(kali㉿kali)-[~/.gnupg]
└─$ gpg --export -a -o witty_public_key.txt                  
                                                                                     
┌──(kali㉿kali)-[~/.gnupg]
└─$ ls
openpgp-revocs.d   pubring.kbx   random_seed  witty_public_key.txt
private-keys-v1.d  pubring.kbx~  trustdb.gpg
                                                                                     
┌──(kali㉿kali)-[~/.gnupg]
└─$ gpg --import witty_public_key.txt                        
gpg: key[REDACTED]: "tryhackme " not changed
gpg: key [REDACTED]: "Paradox " not changed
gpg: key [REDACTED]: "anonforce " not changed
gpg: key [REDACTED]: "witty " not changed
gpg: Total number processed: 4
gpg:              unchanged: 4

**Expected:** ┌──(kali㉿kali)-[~]
└─$ gpg -e anonymous.txt 
You did not specify a user ID. (you may use "-r")

Current recipients:

Enter the user ID.  End with an empty line: witty

Current recipients:
rsa3072/466E734D80B976F9 2022-10-23 "witty "

Enter the user ID.  End with an empty line: stuxnet
gpg: 61E104A66184FBCC: There is no assurance this key belongs to the named user

sub  elg1024/61E104A66184FBCC 2020-03-11 tryhackme 
 Primary key fingerprint: 14B3 794D 5554 349A 715C  DBA0 8F3D A3DE C670 7170
      Subkey fingerprint: 8801 18AB 8F71 8E51 95BC  AD41 61E1 04A6 6184 FBCC

It is NOT certain that the key belongs to the person named
in the user ID.  If you *really* know what you are doing,
you may answer the next question with yes.

Use this key anyway? (y/N) y

Current recipients:
elg1024/61E104A66184FBCC 2020-03-11 "tryhackme "
rsa3072/466E734D80B976F9 2022-10-23 "witty "

Enter the user ID.  End with an empty li
...
┌──(kali㉿kali)-[~]
└─$ gpg --gen-key                    
gpg (GnuPG) 2.2.39; Copyright (C) 2022 g10 Code GmbH
This is free software: you are free to change and redistribute it.
There is NO WARRAN

### analysis: Creating an SSH Key Set

Creating SSH Keys Are you always logging in to SSH with a password? Well, I'm here to tell you to stop. By far, the most secure way to login to SSH is with the use of secure keys. These can be generated by any user and the command will generate their own set of public and private keys to be used with SSH. Like I said - any user can do this. Typically in the user's home directory, they can use the command ssh-keygen to generate their own pair of public and private keys. I've gone ahead and done t

Documented artifact:
spooky@harden:~/.gnupg/private-keys-v1.d$ ssh-keygen
Generating public/private rsa key pair.
Enter file in which to save the key (/home/spooky/.ssh/id_rsa): 
Enter passphrase (empty for no passphrase): 
Enter same passphrase again: 
Your identification has been saved in /home/spooky/.ssh/id_rsa.
Your public key has been saved in /home/spooky/.ssh/id_rsa.pub.
The key fingerprint is:
SHA256:4jTFca3SZgn1vavLr/F0u9WxBLmgiiVb8v6zkoxHK2c spooky@harden
The key's randomart image is:
+---[RSA 2048]----+
|        ..o.     |
|       ..o ....  |
|        oo +.o.  |
|       .. B . o. |
|     o+oS=   ..o |
|     oO+.     ..+|
|     o=oo   . o.+|
|     o.E . . = .o|
|      =.ooo =+oo.|
+----[SHA256]-----+

**Expected:** spooky@harden:~/.ssh$ sudo visudo

User_Alias      ADMINS = spooky
                ADMINS ALL=(ALL) ALL

spooky@harden:~/.ssh$ sudo su
root@harden:/home/spooky/.ssh# cd /root
root@harden:~# ls
root@harden:~# ls -lah
total 32K
drwx------  5 root root 4.0K Oct 23 01:55 .
drwxr-xr-x 24 root root 4.0K Aug 12  2020 ..
-rw-------  1 root root 1.9K Aug 12  2020 .bash_history
-rw-r--r--  1 root root 3.1K Apr  9  2018 .bashrc
drwx------  3 root root 4.0K Oct 23 01:55 .gnupg
drwxr-xr-x  3 root root 4.0K Aug 12  2020 .local
-rw-r--r--  1 root root  148 Aug 17  2015 .profile
drwx------  2 root root 4.0K Aug 12  2020 .ssh
root@harden:~# cd .ssh
root@harden:~/.ssh# ls 
authorized_keys
root@harden:~/.ssh# cat authorized_keys 
root@harden:~/.ssh# cat /home/spooky/.ssh/id_rsa.pub >> authorized_keys 
root@harden:~/.ssh# chmod -R go= ~/.ssh

root@harden:~/.ssh# ls
authorized_keys
root@harden:~/.ssh# cat authorized_keys 
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQC60BEthJS+9f4vm98RSbd6rCaZmr0siibB2F/kibWp/ir

### analysis: Disable Username & Password SSH Login

How to Disable Username & Password SSH Login ﻿You'll only want to do this step after you've verified that your key exchange login works. Otherwise, you risk locking yourself or other users out of the system. To do this, you'll go to the /etc/ssh/sshd_config file and edit the following line to which will completely remove password based logins. Again, BE SURE THAT YOU HAVE CONFIGURED THE KEY EXCHANGE TO WORK PROPERLY or this can completely lock you out from SSH.

**Expected:** PasswordAuthentication no

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Hardening Basics Part 2.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Hardening%20Basics%20Part%202.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
