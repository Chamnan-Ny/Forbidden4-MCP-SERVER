# BioHazard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E50D12E30B33C208`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: BioHazard.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/BioHazard.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

How many open ports? 3* What is the team name in operation STARS alpha team* (found in home page footer)

## Concept

How many open ports? 3* What is the team name in operation STARS alpha team* (found in home page footer)

## Objective

Reproduce the documented solution for BioHazard and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The guard house
- The guard house (command 2)
- The guard house (command 3)
- The Revisit

## Tools

nmap, strings, file, binwalk

## Phases

### analysis: The guard house

After gaining access to the FTP server, you need to solve another puzzle. Where is the hidden directory mentioned by Barry /hidden_closet/* Password for the encrypted file Three picture, three hints: hide, comment and walk away plant42_can_be_destroy_with_vjolt* What is the helmet key flag key 1 + key 2 + key 3 is not enough. You need to do something <REDACTED_FLAG>*

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/biohazard]
└─$ ftp {target_ip}
Connected to {target_ip}.
220 (vsFTPd 3.0.3)
Name ({target_ip}:kali): hunter
331 Please specify the password.
Password: 
230 Login successful.
Remote system type is UNIX.
Using binary mode to transfer files.
ftp> ls
229 Entering Extended Passive Mode (|||46709|)
150 Here comes the directory listing.
-rw-r--r--    1 0        0            7994 Sep 19  2019 001-key.jpg
-rw-r--r--    1 0        0            2210 Sep 19  2019 002-key.jpg
-rw-r--r--    1 0        0            2146 Sep 19  2019 003-key.jpg
-rw-r--r--    1 0        0             121 Sep 19  2019 helmet_key.txt.gpg
-rw-r--r--    1 0        0             170 Sep 20  2019 important.txt
226 Directory send OK.
ftp> get *
local: * remote: *
229 Entering Extended Passive Mode (|||8828|)
550 Failed to open file.
ftp> get all*
local: all* remote: all*
229 Entering Extended Passive Mode (|||51104|)
550 Failed to open file.
ftp> help
Commands may be abbreviated.  Commands are:

!               epsv6           mget            preserve        sendport
$               exit            mkdi

### analysis: The guard house (command 2)

After gaining access to the FTP server, you need to solve another puzzle. Where is the hidden directory mentioned by Barry /hidden_closet/* Password for the encrypted file Three picture, three hints: hide, comment and walk away plant42_can_be_destroy_with_vjolt* What is the helmet key flag key 1 + key 2 + key 3 is not enough. You need to do something <REDACTED_FLAG>*

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/biohazard]
└─$ ls
001-key.jpg  002-key.jpg  003-key.jpg  helmet_key.txt.gpg  important.txt
                                                                                   
┌──(kali㉿kali)-[~/Downloads/biohazard]
└─$ cat important.txt 
Jill,

I think the helmet key is inside the text file, but I have no clue on decrypting stuff. Also, I come across a /hidden_closet/ door but it was locked.

From,
Barry

### analysis: The guard house (command 3)

After gaining access to the FTP server, you need to solve another puzzle. Where is the hidden directory mentioned by Barry /hidden_closet/* Password for the encrypted file Three picture, three hints: hide, comment and walk away plant42_can_be_destroy_with_vjolt* What is the helmet key flag key 1 + key 2 + key 3 is not enough. You need to do something <REDACTED_FLAG>*

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/biohazard]
└─$ binwalk 001-key.jpg 002-key.jpg 003-key.jpg 

Scan Time:     2022-09-17 22:40:52
Target File:   /home/kali/Downloads/biohazard/001-key.jpg
MD5 Checksum:  076b6a86ba92c75d366f0a18b505dcf8
Signatures:    411

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JPEG image data, JFIF standard 1.01

Scan Time:     2022-09-17 22:40:52
Target File:   /home/kali/Downloads/biohazard/002-key.jpg
MD5 Checksum:  060af11c5617fbc4fba1760f0dd52a0d
Signatures:    411

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JPEG image data, JFIF standard 1.01

Scan Time:     2022-09-17 22:40:52
Target File:   /home/kali/Downloads/biohazard/003-key.jpg
MD5 Checksum:  5c407556b6956ba74cda5ce98f8acf08
Signatures:    411

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JPE

### analysis: The Revisit

Done with the puzzle? There are places you have explored before but yet to access. What is the SSH login username You missed a room yep study room :) enter helmet flag then download umbrella_guest* hidden_Closet What is the SSH login password T_virus_rules* Who the STARS bravo team leader Enrico*

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/biohazard]
└─$ ls
001-key.jpg  003-key.jpg  helmet_key.txt.gpg  key-003.txt
002-key.jpg  doom.tar.gz  important.txt
                                                                                   
┌──(kali㉿kali)-[~/Downloads/biohazard]
└─$ mkdir doom                  
                                                                                   
┌──(kali㉿kali)-[~/Downloads/biohazard]
└─$ mv doom.tar.gz doom             
                                                                                   
┌──(kali㉿kali)-[~/Downloads/biohazard]
└─$ cd doom     
                                                                                   
┌──(kali㉿kali)-[~/Downloads/biohazard/doom]
└─$ ls
doom.tar.gz
                                                                                   
┌──(kali㉿kali)-[~/Downloads/biohazard/doom]
└─$ tar -xf doom.tar.gz         
                                                                                   
┌──(kali㉿kali)-[~/Downloads/biohazard/doom]
└─$ ls
doom.tar.gz  eagle_medal.txt
                                                                                   
┌──(kali㉿kali)-[~/Downlo

### analysis: Underground laboratory

Time for the final showdown. Can you escape the nightmare? https://www.guballa.de/vigenere-solver wpbwbxr wpkzg pltwnhro, txrks_xfqsxrd_bvv_fy_rvmexa_ajk weasker login password, stars_members_are_my_guinea_pig Where you found Chris jailcell* Who is the traitor weasker* The login password for the traitor stars_members_are_my_guinea_pig* The name of the ultimate form Tyrant* The root flag <REDACTED_HASH>* (gtofbins env https://gtfobins.github.io/gtfobins/env/ ) [[Credentials Harve

**Expected:** ┌──(kali㉿kali)-[~/Downloads/biohazard/doom]
└─$ ssh weasker@{target_ip}      
The authenticity of host '{target_ip} ({target_ip})' can't be established.
ED25519 key fingerprint is SHA256:dOQYq6o72K3z+Nn6HtAR4ZFXoEZklDafT3VuF728yWc.
This key is not known by any other names
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '{target_ip}' (ED25519) to the list of known hosts.
weasker@{target_ip}'s password: 
<REDACTED_SECRET> to Ubuntu 18.04 LTS (GNU/Linux 4.15.0-20-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

 * Canonical Livepatch is available for installation.
   - Reduce system reboots and improve kernel security. Activate at:
     https://ubuntu.com/livepatch

320 packages can be updated.
58 updates are security updates.

Failed to connect to https://changelogs.ubuntu.com/meta-release-lts. Check your Internet connection o

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `BioHazard.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/BioHazard.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
