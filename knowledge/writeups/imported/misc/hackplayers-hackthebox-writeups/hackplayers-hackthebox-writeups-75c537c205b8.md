# ForwardSlash - Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74B0352E4DB1D51C`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/ForwardSlash/forwardslash-HTB-WU-noraj.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/ForwardSlash/forwardslash-HTB-WU-noraj.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for ForwardSlash - Write-up.

## Concept

Public write-up for ForwardSlash - Write-up.

## Objective

Reproduce the documented solution for ForwardSlash - Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- :
- There is one:
- mains:
- We can also see if there are any other pages:

## Tools

nmap, ffuf, burpsuite, curl, wget, python, file, git

## Phases

### analysis: :

, →

```bash
Nmap scan report for {target_ip}
Host is up (0.022s latency).
Not shown: 65533 closed ports
PORT
STATE SERVICE VERSION
22/tcp open ssh
OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|
2048 3c:3b:eb:54:96:81:1d:da:d7:96:c7:0f:b4:7e:e1:cf (RSA)
|
256 f6:b3:5f:a2:59:e3:1e:57:35:36:c3:fe:5e:3d:1f:66 (ECDSA)
|_ 256 1b:de:b8:07:35:e8:18:2c:19:d8:cc:dd:77:9c:f2:5e (ED25519)
80/tcp open http
Apache httpd 2.4.29 ((Ubuntu))
|_http-server-header: Apache/2.4.29 (Ubuntu)
|_http-title: Did not follow redirect to http://forwardslash.htb
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel
```

**Expected:** # Nmap 7.80 scan initiated Fri Jun 12 13:17:07 2020 as: nmap -sSVC -p- -oA nmap_full
{target_ip}

### analysis: There is one:

, → , →

**Expected:** $ curl http://forwardslash.htb/note.txt
Pain, we were hacked by some skids that call themselves the "Backslash Gang"... I know... That
name...
...
Anyway I am just leaving this note here to say that we still have that backup site so we
should be fine.
...
-chiv

### analysis: mains:

, → , →

**Expected:** $ ffuf -u http://{target_ip}/ -r -c -w
~/CTF/tools/SecLists/Discovery/Web-Content/raft-small-words-lowercase.txt -H 'Host:
...
FUZZ.forwardslash.htb' -fs 1695
...
/'___\ /'___\
/'___\
/\ \__/ /\ \__/ __ __ /\ \__/
\ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
\ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
\ \_\
\ \_\ \ \____/ \ \_\

### analysis: We can also see if there are any other pages:

→ , → ,

**Expected:** $ ffuf -u http://backup.forwardslash.htb/FUZZ -r -c -w
~/CTF/tools/SecLists/Discovery/Web-Content/raft-small-words-lowercase.txt -e .txt,.php -fs
...
288

### analysis: 2020-08-06

, → , →

**Expected:** /'___\ /'___\
/'___\
/\ \__/ /\ \__/ __ __ /\ \__/
\ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
\ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
\ \_\
\ \_\ \ \____/ \ \_\
\/_/
\/_/
\/___/
\/_/
...
v1.1.0-git
________________________________________________
...
:: Method
: GET
:: URL
: http://backup.forwardslash.htb/FUZZ
:: Wordlist
: FUZZ:
/home/noraj/CTF/tools/SecLists/Discovery/Web-Content/raft-small-words-lowercase.txt
...
:: Extensions
: .txt .php
:: Follow redirects : true
:: Calibration
: false
:: Timeout
: 10
:: Threads
: 40
:: Matcher
: Response status: 200,204,301,302,307,401,403
:: Filter
: Response size: 288
________________________________________________
...
login.php
[Status: 200, Size: 1267, Words: 336, Lines: 40]
register.php
[Status: 200, Size: 1490, Words: 426, Lines: 42]
index.php
[Status: 200, Size: 1267, Words: 336, Lines: 40]
logout.php
[Status: 200, Size: 1267, Words: 336, Lines: 40]
config.php
[Status: 200, Size: 0, Words: 1, Lines: 1]
api.php
[Status: 200, Size: 127, Words: 22, Lines: 2]
dev
[Status: 403, Size: 65, Words: 6, Lines: 1]
.
[Status: 200, Size: 1267, Words: 336, Lines: 40]
welcome.php
[Status: 200, Size: 1267, Words: 336, Lines: 40]
environment.php
[Status: 200, Size: 12

### analysis: We can run some commands as root:

→ ,

**Expected:** pain@forwardslash:~/encryptorinator$ sudo -l
Matching Defaults entries for pain on forwardslash:
env_reset, mail_badpass,
secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin
...
User pain may run the following commands on forwardslash:
(root) NOPASSWD: /sbin/cryptsetup luksOpen *
(root) NOPASSWD: /bin/mount /dev/mapper/backup ./mnt/
(root) NOPASSWD: /bin/umount ./mnt/

### analysis: There is a note file talking about a crypto software.

, → , →

**Expected:** pain@forwardslash:~$ cat note.txt
Pain, even though they got into our server, I made sure to encrypt any important files and
then did some crypto magic on the key... I gave you the key in person the other day, so
...
unless these hackers are some crypto experts we should be good to go.
...
-chiv
pain@forwardslash:~$ ls -lhA encryptorinator/
total 8.0K
-rw-r--r-- 1 pain root 165 Jun 3 2019 ciphertext
-rw-r--r-- 1 pain root 931 Jun 3 2019 encrypter.py

### analysis: Now let’s run it:

, → , →

**Expected:** $ ruby bf.rb
Approximate key: ttttttttttttttttt
Partially decrypted text: .$7C..q8..4.l'you liked my new encryption tool, pretty secure huh,
anyway here is the key to the encrypted image from /var/backups/recovery:
...
cB!6%sdH8Ljˆ@Y*$C2cf.

### privilege_escalation: 2.12 Elevation of Privilege: from pain to root

→ ,

**Expected:** $ pain@forwardslash:~/encryptorinator$ file /var/backups/recovery/encrypted_backup.img
/var/backups/recovery/encrypted_backup.img: LUKS encrypted file, ver 1 [aes, xts-plain64,
sha256] UUID: f2a0906a-c412-48db-8c18-3b72443c1bdf

### analysis: First we open the LUKS container and create a mount point.

→ ,

**Expected:** pain@forwardslash:~/encryptorinator$ sudo /sbin/cryptsetup luksOpen
/var/backups/recovery/encrypted_backup.img backup
...
Enter passphrase for /var/backups/recovery/encrypted_backup.img: cB!6%sdH8Ljˆ@Y*$C2cf
...
pain@forwardslash:~/encryptorinator$ mkdir -p /tmp/noraj2/mnt
...
pain@forwardslash:~/encryptorinator$ cd /tmp/noraj2

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/ForwardSlash/forwardslash-HTB-WU-noraj.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/ForwardSlash/forwardslash-HTB-WU-noraj.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
