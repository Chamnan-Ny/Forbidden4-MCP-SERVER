# Takedown

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA8814246525E1AD`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/Takedown/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Takedown/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Identify indicators of compromise of the INFINITY webserver Regain positive control of the INFINITY webserver Prosecute and deny RISOTTO GROUP operators Produce proof of positive control of the target webserver (user.txt and root.txt)

## Concept

Identify indicators of compromise of the INFINITY webserver Regain positive control of the INFINITY webserver Prosecute and deny RISOTTO GROUP operators Produce proof of positive control of the target webserver (user.txt and root.txt)

## Objective

Identify indicators of compromise of the INFINITY webserver Regain positive control of the INFINITY webserver Prosecute and deny RISOTTO GROUP operators Produce proof of positive control of the target webserver (user.txt and root.txt)

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The following malware samples are attributed to RISOTTO GROUP.
- MALWARE COVER NAME | SAMPLE NAME / FILE TYPE | TTP | SHA256 HASH
- HAYDAY | cannonball.exe | Data Exfiltration | bd98f01b81fa4b671568d31fdc047fab76a2b7ce91352a029f27ce7f15ad401b
- SHINESPARK | pspsps.ps1 | Initial Access | 450a60c214b7bbe186938d20830aa6402cf013af17d6751f6fe7b106deb4021e
- SYNTHWAVE | whoHas.vbs | Encryption for Impact | d8a928b2043db77e340b523547bf16cb4aa483f0645fe0a290ed1f20aab76257
- CHEAPCOLOGNE | mstupdater.exe | Persistence | ee13f4a800cffe4ff2eaafd56da207b0e583fac54d663ca561870e1bc4eeaad6
- MAGICSTACK | urllib32.dll | Lateral Movement | ce0b1888dde30a95e35f9bcf0d914b63764107f15fb57c5606e29b06f08874a1
- GUNRUNNER | favicon.ico | Initial Access | 80e19a10aca1fd48388735a8e2cfc8021724312e1899a1ed8829db9003c2b2dc

## Tools

nmap, gobuster, dirb, curl, wget, netcat, python, strings, file, tcpdump, docker, dig

## Phases

### analysis: Background

We have reason to believe a corporate webserver has been compromised by RISOTTO GROUP. Cyber interdiction is authorized for this operation. Find their teamserver and take it down. Difficulty: Insane Overall difficulty for me: Hard Initial foothold: Very hard Privilege escalation: Easy

Documented artifact:
(AUTHOR'S NOTE: This THM room should be treated as a work of fiction. The author of this room does not condone unauthorized hacking of anything for any reason. Hacking back is a crime.)

IMPORTANT: Make sure to add the IP address as takedown.thm.local to your /etc/hosts file.

Good morning, operator! The Commanding Officer is very excited about this mission. The mission brief is ready for you.

Click "Download Task Files" to download the mission brief. Read it carefully!

When you are ready, proceed with the operation.

### analysis: COMMAND AND SIGNAL

The Commanding Officer of this operation is LtCol Shelly “AJAX” Jackson. This OPORD is active upon receipt.

Documented artifact:
VM IP: {target_ip}

REMINDER: Make sure to add the IP address as takedown.thm.local to your /etc/hosts file.

Note: This VM may take about 5-8 minutes to fully initialize. A basic Nmap scan (nmap -sC -sV takedown.thm.local) should indicate two open ports.

### analysis: HTTP on Port 80

In robots.txt, we can see there is a /favicon.ico file, which is the GUNRUNNER malware: We can download that malware for reverse engineering via wget: According to file command's output, it's an PE32+ executable, not an icon image file. Now, we can use strings to list all the strings inside that executable: We can see that it's a C2 (Command and Control) malware. Let's continue our enumeration process: Gobuster: /inc/: Found /inc/sendEmail.php: Nothing useful. /images/: The shutterbug.jpg.bak lo

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# curl -s http://takedown.thm.local/robots.txt  
User-agent: *
Disallow: /favicon.ico

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# wget http://takedown.thm.local/favicon.ico
[...]

┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# file favicon.ico 
favicon.ico: PE32+ executable (GUI) x86-64, for MS Windows

┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# sha256sum favicon.ico 
80e19a10aca1fd48388735a8e2cfc8021724312e1899a1ed8829db9003c2b2dc  favicon.ico
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# strings favicon.ico
[...]
@/download
@data
@Could not read file: 
@[x] Download args: download [agent source] [server destination]
[*] For example: download C:\Windows\Temp\foo.exe /home/kali/foo.exe
@http://takedown.thm.local/
@File written!
@[+] Downloaded 
@/upload
@/api/agents/
@file
@ from C2 server
@[*] Ready to receive 
@[x] Upload args: upload [server source] [agent destination]
[*] For example: upload foo.exe C:\Windows\Temp\foo.exe
[...]
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# gobuster dir -u http://takedown.thm.local/ -w /usr/share/wordlists/dirb/common.txt -t 100
[...]
/css                  (Status: 301) [Size: 322] [--> http://takedown.thm.local/css/]
/fonts                (Status: 301) [Size: 324] [--> http://takedown.thm.local/fonts/]
/images

### analysis: HTTP on Port 80 (command 2)

In robots.txt, we can see there is a /favicon.ico file, which is the GUNRUNNER malware: We can download that malware for reverse engineering via wget: According to file command's output, it's an PE32+ executable, not an icon image file. Now, we can use strings to list all the strings inside that executable: We can see that it's a C2 (Command and Control) malware. Let's continue our enumeration process: Gobuster: /inc/: Found /inc/sendEmail.php: Nothing useful. /images/: The shutterbug.jpg.bak lo

```php
┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# curl -s http://takedown.thm.local/inc/sendEmail.php
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# wget http://takedown.thm.local/favicon.ico
[...]

┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# file favicon.ico 
favicon.ico: PE32+ executable (GUI) x86-64, for MS Windows

┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# sha256sum favicon.ico 
80e19a10aca1fd48388735a8e2cfc8021724312e1899a1ed8829db9003c2b2dc  favicon.ico
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# strings favicon.ico
[...]
@/download
@data
@Could not read file: 
@[x] Download args: download [agent source] [server destination]
[*] For example: download C:\Windows\Temp\foo.exe /home/kali/foo.exe
@http://takedown.thm.local/
@File written!
@[+] Downloaded 
@/upload
@/api/agents/
@file
@ from C2 server
@[*] Ready to receive 
@[x] Upload args: upload [server source] [agent destination]
[*] For example: upload foo.exe C:\Windows\Temp\foo.exe
[...]
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# gobuster dir -u http://takedown.thm.local/ -w /usr/share/wordlists/dirb/common.txt -t 100
[...]
/css                  (Status: 301) [Size: 322] [--> http://takedown.thm.local/css/]
/fonts                (Status: 301) [Size: 324] [--> http://takedown.thm.local/fonts/]
/images

### analysis: HTTP on Port 80 (command 3)

In robots.txt, we can see there is a /favicon.ico file, which is the GUNRUNNER malware: We can download that malware for reverse engineering via wget: According to file command's output, it's an PE32+ executable, not an icon image file. Now, we can use strings to list all the strings inside that executable: We can see that it's a C2 (Command and Control) malware. Let's continue our enumeration process: Gobuster: /inc/: Found /inc/sendEmail.php: Nothing useful. /images/: The shutterbug.jpg.bak lo

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# file shutterbug.jpg.bak 
shutterbug.jpg.bak: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=9e3c7f037a52f26b1982f131013708f59786d773, for GNU/Linux 3.2.0, not stripped

┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# sha256sum shutterbug.jpg.bak 
265d515fbe1e8e19da9adeabebb4e197e2739dad60d38511d5d23de4fbcf3970  shutterbug.jpg.bak

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# wget http://takedown.thm.local/favicon.ico
[...]

┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# file favicon.ico 
favicon.ico: PE32+ executable (GUI) x86-64, for MS Windows

┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# sha256sum favicon.ico 
80e19a10aca1fd48388735a8e2cfc8021724312e1899a1ed8829db9003c2b2dc  favicon.ico
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# strings favicon.ico
[...]
@/download
@data
@Could not read file: 
@[x] Download args: download [agent source] [server destination]
[*] For example: download C:\Windows\Temp\foo.exe /home/kali/foo.exe
@http://takedown.thm.local/
@File written!
@[+] Downloaded 
@/upload
@/api/agents/
@file
@ from C2 server
@[*] Ready to receive 
@[x] Upload args: upload [server source] [agent destination]
[*] For example: upload foo.exe C:\Windows\Temp\foo.exe
[...]
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# gobuster dir -u http://takedown.thm.local/ -w /usr/share/wordlists/dirb/common.txt -t 100
[...]
/css                  (Status: 301) [Size: 322] [--> http://takedown.thm.local/css/]
/fonts                (Status: 301) [Size: 324] [--> http://takedown.thm.local/fonts/]
/images

### analysis: webadmin-lowpriv to root

In pspy, I found that there is a weird binary is running: I also discovered some weird files in /dev/shm: After some googling, I found that binary is a rootkit from a GitHub repository : Hmm... So, that means I can escalate to root by sending a signal 64 to any pid via kill?? And I'm root! :D

**Expected:** webadmin-lowpriv@www-infinity:~$ /tmp/pspy
[...]
2022/10/02 06:59:59 CMD: UID=1001 PID=1918   | /usr/share/diamorphine_secret/svcgh0st

webadmin-lowpriv@www-infinity:~$ ls -lah /usr/share/diamorphine_secret/svcgh0st
-rwxr-xr-x 1 webadmin-lowpriv webadmin-lowpriv 171K Jul 26 21:39 /usr/share/diamorphine_secret/svcgh0st

webadmin-lowpriv@www-infinity:~$ file /usr/share/diamorphine_secret/svcgh0st
/usr/share/diamorphine_secret/svcgh0st: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=d677fc235a38037ad571588beee071b1f673d321, for GNU/Linux 3.2.0, stripped
...
webadmin-lowpriv@www-infinity:~$ ls -lah /dev/shm
total 68K
drwxrwxrwt  2 root root  280 Oct  2 03:29 .
drwxr-xr-x 18 root root 3.9K Oct  2 03:30 ..
-rw-r--r--  1 root root  11K Oct  2 03:29 diamorphine.c
-rw-r--r--  1 root root  642 Oct  2 03:29 diamorphine.h
-rw-r--r--  1 root root  12K Oct  2 03:29 diamorphine.ko
-rw-r--r--  1 root root   29 Oct  2 03:29 diamorphine.mod
-rw-r--r--  1 root root 1.2K Oct  2 03:29 diamorphine.mod.c
-rw-r--r--  1 root root 4.0K Oct  2 03:29 diamorphine.mod.o
-rw-r--r--  1 root root 9.1K Oct  2 03:29 diamorphine.o
-rw

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/Takedown/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Takedown/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
