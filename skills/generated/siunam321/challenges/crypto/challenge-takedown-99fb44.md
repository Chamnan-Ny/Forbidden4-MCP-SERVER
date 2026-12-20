---
id: challenge-takedown-99fb44
name: Takedown
description: Identify indicators of compromise of the INFINITY webserver Regain positive control of the INFINITY webserver Prosecute and deny RISOTTO GROUP operators Produce proof of positive control of the target webserver (user.txt and root.txt)
category: crypto
triggers: [takedown, rsa, tryhackme]
tools: [nmap, gobuster, dirb, curl, wget, netcat, python, strings, file, tcpdump, docker, dig]
artifacts: [.txt, .jpg, .so]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-35b0dcf16f0c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Takedown

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-35b0dcf16f0c.json` (`TECH-DA8814246525E1AD`)
**Source validation:** `imported`

## When to use

- Takedown
- rsa
- TryHackMe

## Steps

### 1. Background

We have reason to believe a corporate webserver has been compromised by RISOTTO GROUP. Cyber interdiction is authorized for this operation. Find their teamserver and take it down. Difficulty: Insane Overall difficulty for me: Hard Initial foothold: Very hard Privilege escalation: Easy Documented artifact: (AUTHOR'S NOTE: This THM room should be treated as a work of fiction. The author of this room does not condone unauthorized hacking of anything for any reason. Hacking back is a crime.) IMPORTANT: Make sure to add the IP address as takedown.thm.local to your /etc/hosts file. Good morning, operator! The Commanding Officer is very excited about this mission. The mission brief is ready for you. Click "Download Task Files" to download the mission brief. Read it carefully! When you are ready, proceed with the operation.

### 2. COMMAND AND SIGNAL

The Commanding Officer of this operation is LtCol Shelly “AJAX” Jackson. This OPORD is active upon receipt. Documented artifact: VM IP: {target_ip} REMINDER: Make sure to add the IP address as takedown.thm.local to your /etc/hosts file. Note: This VM may take about 5-8 minutes to fully initialize. A basic Nmap scan (nmap -sC -sV takedown.thm.local) should indicate two open ports.

### 3. HTTP on Port 80

In robots.txt, we can see there is a /favicon.ico file, which is the GUNRUNNER malware: We can download that malware for reverse engineering via wget: According to file command's output, it's an PE32+ executable, not an icon image file. Now, we can use strings to list all the strings inside that executable: We can see that it's a C2 (Command and Control) malware. Let's continue our enumeration process: Gobuster: /inc/: Found /inc/sendEmail.php: Nothing useful. /images/: The shutterbug.jpg.bak lo Documented artifact: ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# curl -s http://takedown.thm.local/robots.txt User-agent: * Disallow: /favicon.ico

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# wget http://takedown.thm.local/favicon.ico [...] ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# file favicon.ico favicon.ico: PE32+ executable (GUI) x86-64, for MS Windows ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# sha256sum favicon.ico 80e19a10aca1fd48388735a8e2cfc8021724312e1899a1ed8829db9003c2b2dc favicon.ico ... ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# strings favicon.ico [...] @/download @data @Could not read file: @[x] Download args: dow

### 4. HTTP on Port 80 (command 2)

In robots.txt, we can see there is a /favicon.ico file, which is the GUNRUNNER malware: We can download that malware for reverse engineering via wget: According to file command's output, it's an PE32+ executable, not an icon image file. Now, we can use strings to list all the strings inside that executable: We can see that it's a C2 (Command and Control) malware. Let's continue our enumeration process: Gobuster: /inc/: Found /inc/sendEmail.php: Nothing useful. /images/: The shutterbug.jpg.bak lo

```bash
┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown]
└─# curl -s http://takedown.thm.local/inc/sendEmail.php
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# wget http://takedown.thm.local/favicon.ico [...] ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# file favicon.ico favicon.ico: PE32+ executable (GUI) x86-64, for MS Windows ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# sha256sum favicon.ico 80e19a10aca1fd48388735a8e2cfc8021724312e1899a1ed8829db9003c2b2dc favicon.ico ... ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# strings favicon.ico [...] @/download @data @Could not read file: @[x] Download args: dow

### 5. HTTP on Port 80 (command 3)

In robots.txt, we can see there is a /favicon.ico file, which is the GUNRUNNER malware: We can download that malware for reverse engineering via wget: According to file command's output, it's an PE32+ executable, not an icon image file. Now, we can use strings to list all the strings inside that executable: We can see that it's a C2 (Command and Control) malware. Let's continue our enumeration process: Gobuster: /inc/: Found /inc/sendEmail.php: Nothing useful. /images/: The shutterbug.jpg.bak lo Documented artifact: ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# file shutterbug.jpg.bak shutterbug.jpg.bak: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=9e3c7f037a52f26b1982f131013708f59786d773, for GNU/Linux 3.2.0, not stripped ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# sha256sum shutterbug.jpg.bak 265d515fbe1e8e19da9adeabebb4e197e2739dad60d38511d5d23de4fbcf3970 shutterbug.jpg.bak

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# wget http://takedown.thm.local/favicon.ico [...] ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# file favicon.ico favicon.ico: PE32+ executable (GUI) x86-64, for MS Windows ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# sha256sum favicon.ico 80e19a10aca1fd48388735a8e2cfc8021724312e1899a1ed8829db9003c2b2dc favicon.ico ... ┌──(root🌸siunam)-[~/ctf/thm/ctf/Takedown] └─# strings favicon.ico [...] @/download @data @Could not read file: @[x] Download args: dow

### 6. webadmin-lowpriv to root

In pspy, I found that there is a weird binary is running: I also discovered some weird files in /dev/shm: After some googling, I found that binary is a rootkit from a GitHub repository : Hmm... So, that means I can escalate to root by sending a signal 64 to any pid via kill?? And I'm root! :D

**Expected:** webadmin-lowpriv@www-infinity:~$ /tmp/pspy [...] 2022/10/02 06:59:59 CMD: UID=1001 PID=1918 | /usr/share/diamorphine_secret/svcgh0st webadmin-lowpriv@www-infinity:~$ ls -lah /usr/share/diamorphine_secret/svcgh0st -rwxr-xr-x 1 webadmin-lowpriv webadmin-lowpriv 171K Jul 26 21:39 /usr/share/diamorphine_secret/svcgh0st webadmin-lowpriv@www-infinity:~$ file /usr/share/diamorphine_secret/svcgh0st /usr/share/diamorphine_secret/svcgh0st: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamicall

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
