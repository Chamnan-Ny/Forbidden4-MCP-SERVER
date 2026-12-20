# Challenge 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-433BA7161EC1060E`
> Repository: Dvd848/CTFs
> Original path: 2020_Hoshen/Challenge1.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Hoshen/Challenge1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2020 Hoshen
**Difficulty:** 

## Description

After entering the challenge, we arrive to a Kibana dashboard with the following description: The windows 10 user at {target_ip} was attacked on February 5th. Find out what happened and help him revert the damage!

## Concept

After entering the challenge, we arrive to a Kibana dashboard with the following description: The windows 10 user at {target_ip} was attacked on February 5th. Find out what happened and help him revert the damage!

## Objective

Reproduce the documented solution for Challenge 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Logs
- Logs (command 2)
- Logs (command 3)
- Samba: {target_ip}

## Tools

python, file, smbclient, pycryptodome

## Phases

### analysis: Logs

The dashboard links to a series of 69 event logs which shed some light on the attack. The logs are visible via the Kibana GUI and are available in JSON format as well. The message member usually contained a summary of each event. We'll use the following script to display it: Let's take a look at the interesting events. First, a program called encrypt.exe is creating (or encrypting) a file called classified_document.txt. It also hides a key in the registry: It starts loading many Python crypto mo

```python
import json, argparse

parser = argparse.ArgumentParser(description='JSON Log Viewer')
parser.add_argument('-f', '--file_id', required = True, help = 'JSON file ID')
args = parser.parse_args()

with open("{}.txt".format(args.file_id), 'r') as f:
    contents = f.read()
    j = json.loads(contents)
    print (j["_source"]["message"])
```

### analysis: Logs (command 2)

The dashboard links to a series of 69 event logs which shed some light on the attack. The logs are visible via the Kibana GUI and are available in JSON format as well. The message member usually contained a summary of each event. We'll use the following script to display it: Let's take a look at the interesting events. First, a program called encrypt.exe is creating (or encrypting) a file called classified_document.txt. It also hides a key in the registry: It starts loading many Python crypto mo

```bash
root@kali:/media/sf_CTFs/hoshen/1/json# python3 view.py -f 6
File created:
RuleName:
UtcTime: 2020-02-05 15:16:21.519
ProcessGuid: {e01e78ba-dc45-5e3a-0000-00105bf4f621}
ProcessId: 13208
Image: C:\Users\user07\Downloads\encrypt.exe
TargetFilename: C:\Users\user07\Downloads\classified_document.txt
CreationUtcTime: 2020-01-20 12:29:02.272
```

### analysis: Logs (command 3)

The dashboard links to a series of 69 event logs which shed some light on the attack. The logs are visible via the Kibana GUI and are available in JSON format as well. The message member usually contained a summary of each event. We'll use the following script to display it: Let's take a look at the interesting events. First, a program called encrypt.exe is creating (or encrypting) a file called classified_document.txt. It also hides a key in the registry: It starts loading many Python crypto mo

```bash
root@kali:/media/sf_CTFs/hoshen/1/json# python3 view.py -f 8
Registry value set:
RuleName: technique_id=T1183,technique_name=Image File Execution Options Injection
EventType: SetValue
UtcTime: 2020-02-05 15:16:21.488
ProcessGuid: {e01e78ba-dc45-5e3a-0000-00105bf4f621}
ProcessId: 13208
Image: C:\Users\user07\Downloads\encrypt.exe
TargetObject: HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\challenge.exe\keyPath
Details: HKEY_USERS\S-1-5-18\Software\Microsoft\CTF\HiddenKey
```

### analysis: Samba: {target_ip}

Let's take a look at what samba shares are available over the system that was attacked using the credentials we found. Using smbmap we can get a few more details: So this user has read-only access to IPC$ and user07. Let's start by accessing the disk: We were able to download classified_document.txt but the server connection was problematic and reading the 80MB rar file kept failing. Let's use smbget instead, since it supports resuming: Now we have two files. The first one is a base64-encoded bi

```bash
root@kali:/media/sf_CTFs/hoshen/1# smbclient -L {target_ip} -U user07%ClngP@ss

        Sharename       Type      Comment
        ---------       ----      -------
        ADMIN$          Disk      Remote Admin
        C$              Disk      Default share
        D$              Disk      Default share
        IPC$            IPC       Remote IPC
        user07          Disk
SMB1 disabled -- no workgroup available
```

**Expected:** root@kali:/media/sf_CTFs/hoshen/1# smbmap -H {target_ip} -u user07 -p ClngP@ss
[+] Finding open SMB ports....
[+] User SMB session established on {target_ip}...
[+] IP: {target_ip}:445 Name: {target_ip}
        Disk                                                    Permissions     Comment
        ----                                                    -----------     -------
        ADMIN$                                                  NO ACCESS       Remote Admin
        C$                                                      NO ACCESS       Default share
        D$                                                      NO ACCESS       Default share
        .
        fr--r--r--                3 Mon Jan  1 02:20:54 1601    InitShutdown
        fr--r--r--                4 Mon Jan  1 02:20:54 1601    lsass
        fr--r--r--                4 Mon Jan  1 02:20:54 1601    ntsvcs
        fr--r--r--                3 Mon Jan  1 02:20:54 1601    scerpc
        fr--r--r--                1 Mon J
...
fr--r--r--                4 Mon Jan  1 02:20:54 1601    winreg
        IPC$                                                    READ ONLY       Remote IPC

### analysis: Samba: {target_ip} (command 2)

Let's take a look at what samba shares are available over the system that was attacked using the credentials we found. Using smbmap we can get a few more details: So this user has read-only access to IPC$ and user07. Let's start by accessing the disk: We were able to download classified_document.txt but the server connection was problematic and reading the 80MB rar file kept failing. Let's use smbget instead, since it supports resuming: Now we have two files. The first one is a base64-encoded bi

```bash
root@kali:/media/sf_CTFs/hoshen/1# smbclient //{target_ip}/user07 -U user07%ClngP@ss -m SMB2 -t 120
Try "help" to get a list of possible commands.
smb: \> cd Downloads
smb: \Downloads\> dir
  .                                   D        0  Wed Feb  5 17:29:40 2020
  ..                                  D        0  Wed Feb  5 17:29:40 2020
  Challenge2.pcap.rar                 A 82637414  Wed Jan 29 17:03:49 2020
  classified_document.txt             A       44  Wed Jan 29 17:11:21 2020
  desktop.ini                       AHS      282  Tue Jan 14 11:31:50 2020

                33147387 blocks of size 4096. 27683659 blocks available
smb: \Downloads\> get classified_document.txt
getting file \Downloads\classified_document.txt of size 44 as classified_document.txt (0.0 KiloBytes/sec) (average 0.0 KiloBytes/sec)
smb: \Downloads\> get Challenge2.pcap.rar
parallel_read returned NT_STATUS_IO_TIMEOUT
smb: \Downloads\> getting file \Downloads\Challenge2.pcap.rar of size 82637414 as Challenge2.pcap.rar SMBecho failed (NT_STATUS_CONNECTION_RESET). The connection is disconnected now
```

**Expected:** root@kali:/media/sf_CTFs/hoshen/1# smbmap -H {target_ip} -u user07 -p ClngP@ss
[+] Finding open SMB ports....
[+] User SMB session established on {target_ip}...
[+] IP: {target_ip}:445 Name: {target_ip}
        Disk                                                    Permissions     Comment
        ----                                                    -----------     -------
        ADMIN$                                                  NO ACCESS       Remote Admin
        C$                                                      NO ACCESS       Default share
        D$                                                      NO ACCESS       Default share
        .
        fr--r--r--                3 Mon Jan  1 02:20:54 1601    InitShutdown
        fr--r--r--                4 Mon Jan  1 02:20:54 1601    lsass
        fr--r--r--                4 Mon Jan  1 02:20:54 1601    ntsvcs
        fr--r--r--                3 Mon Jan  1 02:20:54 1601    scerpc
        fr--r--r--                1 Mon J
...
fr--r--r--                4 Mon Jan  1 02:20:54 1601    winreg
        IPC$                                                    READ ONLY       Remote IPC

### analysis: Samba: {target_ip} (command 3)

Let's take a look at what samba shares are available over the system that was attacked using the credentials we found. Using smbmap we can get a few more details: So this user has read-only access to IPC$ and user07. Let's start by accessing the disk: We were able to download classified_document.txt but the server connection was problematic and reading the 80MB rar file kept failing. Let's use smbget instead, since it supports resuming: Now we have two files. The first one is a base64-encoded bi

```bash
root@kali:/media/sf_CTFs/hoshen/1# smbget -U user07 -D smb://{target_ip}/user07/Downloads/Challenge2.pcap.rar
Password for [user07] connecting to //user07/{target_ip}:
Using workgroup WORKGROUP, user user07
................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................Can't read 64000 bytes at offset 35840000, file smb://{target_ip}/user07/Downloads/Challenge2.pcap.rar
root@kali:/media/sf_CTFs/hoshen/1# smbget -U user07 -D -r smb://{target_ip}/user07/Downloads/Challenge2.pcap.rar
Password for [user07] connecting to //user07/{target_ip}:
Using workgroup WORKGROUP, user user07
............................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
smb://{target_ip}/user07/Downloads/Challenge2.pcap.rar downloaded
Downloaded 44.63MB in 254 seconds
```

**Expected:** root@kali:/media/sf_CTFs/hoshen/1# smbmap -H {target_ip} -u user07 -p ClngP@ss
[+] Finding open SMB ports....
[+] User SMB session established on {target_ip}...
[+] IP: {target_ip}:445 Name: {target_ip}
        Disk                                                    Permissions     Comment
        ----                                                    -----------     -------
        ADMIN$                                                  NO ACCESS       Remote Admin
        C$                                                      NO ACCESS       Default share
        D$                                                      NO ACCESS       Default share
        .
        fr--r--r--                3 Mon Jan  1 02:20:54 1601    InitShutdown
        fr--r--r--                4 Mon Jan  1 02:20:54 1601    lsass
        fr--r--r--                4 Mon Jan  1 02:20:54 1601    ntsvcs
        fr--r--r--                3 Mon Jan  1 02:20:54 1601    scerpc
        fr--r--r--                1 Mon J
...
fr--r--r--                4 Mon Jan  1 02:20:54 1601    winreg
        IPC$                                                    READ ONLY       Remote IPC

### analysis: Samba: {target_ip}

Let's move on to the next IP we found in the logs: {target_ip}. Looks like there's an open share here which doesn't require a password: We got another pair of credentials:

```bash
root@kali:/media/sf_CTFs/hoshen/1# smbclient //{target_ip}/Creds
Enter WORKGROUP\root's password:
Try "help" to get a list of possible commands.
smb: \> dir
  .                                   D        0  Sun Jan 19 11:12:30 2020
  ..                                  D        0  Mon Jan 20 19:50:22 2020
  credenitals.txt                     N       38  Sun Jan 19 11:12:30 2020

                30309264 blocks of size 1024. 26883336 blocks available
smb: \> get credenitals.txt
getting file \credenitals.txt of size 38 as credenitals.txt (0.0 KiloBytes/sec) (average 0.0 KiloBytes/sec)
```

**Expected:** root@kali:/media/sf_CTFs/hoshen/1# smbmap -H {target_ip}
[+] Finding open SMB ports....
[+] Guest SMB session established on {target_ip}...
[+] IP: {target_ip}:445      Name: {target_ip}
        Disk                                                    Permissions     Comment
        ----                                                    -----------     -------
        print$                                                  NO ACCESS       Printer Drivers
        share                                                   NO ACCESS       Samba on Ubuntu
        sharenopass                                             NO ACCESS
        .
        dr--r--r--                0 Sun Jan 19 11:12:30 2020    .
        dr--r--r--                0 Mon Jan 20 19:50:22 2020    ..
        fr--r--r--               38 Sun Jan 19 11:12:30 2020    credenitals.txt
        Creds                                                   READ ONLY
        IPC$                                                  
...
root@kali:/media/sf_CTFs/hoshen/1# cat credenitals.txt
username: cuser
password: <REDACTED_SECRET>

### analysis: SSH: {target_ip}

Using the credentials we just found, let's SSH into the machine: We find here another (encrypted) RAR archive: We need to find the password somewhere in the system. It's time to perform system enumeration. A script such as LinEnum can help us. After running the script, the first result that should stand out is the fact that we can read /etc/shadow: In theory we can try using the passowrd hashes to recover the passwords. However, this might take a while, especially since the hash algorithm used i

```bash
root@kali:/media/sf_CTFs/hoshen/1# sshpass -p Sec0ndPh@se ssh cuser@{target_ip}
Welcome to Ubuntu 18.04.3 LTS (GNU/Linux 5.0.0-1027-azure x86_64)

Last login: Sat Feb  8 22:20:49 2020 from {target_ip}
cuser@HoshenCtf2:~$
```

**Expected:** cuser@HoshenCtf2:~$ find / -type f -name "*.rar" 2>/dev/null
/var/local/decrypt.rar.rar
cuser@HoshenCtf2:~$ cd /var/local/
cuser@HoshenCtf2:/var/local$ ls -al
total 16
drwxrwsr-x  3 root staff 4096 Jan 20 17:50 .
drwxr-xr-x 13 root root  4096 Dec 18 19:14 ..
drwxr-sr-x  2 root staff 4096 Jan 19 09:12 Creds
-rwxr-xr-x  1 root root   947 Jan 20 15:43 decrypt.rar.rar
cuser@HoshenCtf2:/var/local$ cd Creds/
cuser@HoshenCtf2:/var/local/Creds$ ls
credenitals.txt
cuser@HoshenCtf2:/var/local/Creds$ cat credenitals.txt
username: cuser
password: <REDACTED_SECRET>
...
[+] We can read the shadow file!
root:$6$eTbDRaoQ$f1aycF/9chbCHeIwkwR20QbaVvjxyhFZQr9kNDUb.EB85SbSr8l07nXzq0R7BmjSY.xsPRSQVFt.BaDmI9eFH/:18298:0:99999:7:::
daemon:*:18248:0:99999:7:::
bin:*:18248:0:99999:7:::
sys:*:18248:0:99999:7:::
sync:*:18248:0:99999:7:::
games:*:18248:0:99999:7:::
man:*:18248:0:99999:7:::
lp:*:18248:0:99999:7:::
mail:*:18248:0:99999:7:::
news:*:18248:0:99999:7:::
uucp:*:18248:0:99999:7:::
proxy:*:18248:0:99999:7:::
www-data:*:18248:0:99999:7:::
backup:*:18248:0:99999:7:::
list:*:18248:0:99999:7:::
irc:*:18248:0:99999:7:::
gnats:*:18248:0:99999:7:::
nobody:*:18248:0:99999:7:::
systemd-network:*:18248:0:99999:

### analysis: SSH: {target_ip} (command 2)

Using the credentials we just found, let's SSH into the machine: We find here another (encrypted) RAR archive: We need to find the password somewhere in the system. It's time to perform system enumeration. A script such as LinEnum can help us. After running the script, the first result that should stand out is the fact that we can read /etc/shadow: In theory we can try using the passowrd hashes to recover the passwords. However, this might take a while, especially since the hash algorithm used i

```bash
root@kali:/media/sf_CTFs/hoshen/1# unrar x -pB@B@B@Y3R decrypt.rar.rar

UNRAR 5.50 freeware      Copyright (c) 1993-2017 Alexander Roshal

Extracting from decrypt.rar.rar

Creating    decrypt.rar                                               OK
Extracting  decrypt.rar/decrypt.rar                                   OK
All OK
```

**Expected:** cuser@HoshenCtf2:~$ find / -type f -name "*.rar" 2>/dev/null
/var/local/decrypt.rar.rar
cuser@HoshenCtf2:~$ cd /var/local/
cuser@HoshenCtf2:/var/local$ ls -al
total 16
drwxrwsr-x  3 root staff 4096 Jan 20 17:50 .
drwxr-xr-x 13 root root  4096 Dec 18 19:14 ..
drwxr-sr-x  2 root staff 4096 Jan 19 09:12 Creds
-rwxr-xr-x  1 root root   947 Jan 20 15:43 decrypt.rar.rar
cuser@HoshenCtf2:/var/local$ cd Creds/
cuser@HoshenCtf2:/var/local/Creds$ ls
credenitals.txt
cuser@HoshenCtf2:/var/local/Creds$ cat credenitals.txt
username: cuser
password: <REDACTED_SECRET>
...
[+] We can read the shadow file!
root:$6$eTbDRaoQ$f1aycF/9chbCHeIwkwR20QbaVvjxyhFZQr9kNDUb.EB85SbSr8l07nXzq0R7BmjSY.xsPRSQVFt.BaDmI9eFH/:18298:0:99999:7:::
daemon:*:18248:0:99999:7:::
bin:*:18248:0:99999:7:::
sys:*:18248:0:99999:7:::
sync:*:18248:0:99999:7:::
games:*:18248:0:99999:7:::
man:*:18248:0:99999:7:::
lp:*:18248:0:99999:7:::
mail:*:18248:0:99999:7:::
news:*:18248:0:99999:7:::
uucp:*:18248:0:99999:7:::
proxy:*:18248:0:99999:7:::
www-data:*:18248:0:99999:7:::
backup:*:18248:0:99999:7:::
list:*:18248:0:99999:7:::
irc:*:18248:0:99999:7:::
gnats:*:18248:0:99999:7:::
nobody:*:18248:0:99999:7:::
systemd-network:*:18248:0:99999:

### analysis: SSH: {target_ip} (command 3)

Using the credentials we just found, let's SSH into the machine: We find here another (encrypted) RAR archive: We need to find the password somewhere in the system. It's time to perform system enumeration. A script such as LinEnum can help us. After running the script, the first result that should stand out is the fact that we can read /etc/shadow: In theory we can try using the passowrd hashes to recover the passwords. However, this might take a while, especially since the hash algorithm used i

```bash
root@kali:/media/sf_CTFs/hoshen/1/decrypt.rar# unrar x -pShP1GGy decrypt.rar

UNRAR 5.50 freeware      Copyright (c) 1993-2017 Alexander Roshal

Extracting from decrypt.rar

Extracting  decrypt.py                                                OK
All OK
```

**Expected:** cuser@HoshenCtf2:~$ find / -type f -name "*.rar" 2>/dev/null
/var/local/decrypt.rar.rar
cuser@HoshenCtf2:~$ cd /var/local/
cuser@HoshenCtf2:/var/local$ ls -al
total 16
drwxrwsr-x  3 root staff 4096 Jan 20 17:50 .
drwxr-xr-x 13 root root  4096 Dec 18 19:14 ..
drwxr-sr-x  2 root staff 4096 Jan 19 09:12 Creds
-rwxr-xr-x  1 root root   947 Jan 20 15:43 decrypt.rar.rar
cuser@HoshenCtf2:/var/local$ cd Creds/
cuser@HoshenCtf2:/var/local/Creds$ ls
credenitals.txt
cuser@HoshenCtf2:/var/local/Creds$ cat credenitals.txt
username: cuser
password: <REDACTED_SECRET>
...
[+] We can read the shadow file!
root:$6$eTbDRaoQ$f1aycF/9chbCHeIwkwR20QbaVvjxyhFZQr9kNDUb.EB85SbSr8l07nXzq0R7BmjSY.xsPRSQVFt.BaDmI9eFH/:18298:0:99999:7:::
daemon:*:18248:0:99999:7:::
bin:*:18248:0:99999:7:::
sys:*:18248:0:99999:7:::
sync:*:18248:0:99999:7:::
games:*:18248:0:99999:7:::
man:*:18248:0:99999:7:::
lp:*:18248:0:99999:7:::
mail:*:18248:0:99999:7:::
news:*:18248:0:99999:7:::
uucp:*:18248:0:99999:7:::
proxy:*:18248:0:99999:7:::
www-data:*:18248:0:99999:7:::
backup:*:18248:0:99999:7:::
list:*:18248:0:99999:7:::
irc:*:18248:0:99999:7:::
gnats:*:18248:0:99999:7:::
nobody:*:18248:0:99999:7:::
systemd-network:*:18248:0:99999:

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Hoshen/Challenge1.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Hoshen/Challenge1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
