---
id: challenge-takedown-82c3ae
name: Takedown (454463)
description: We have reason to believe a corporate webserver has been compromised by RISOTTO GROUP. Cyber interdiction is authorized for this operation. Find their teamserver and take it down.
category: crypto
triggers: [takedown, rsa, unknown]
tools: [nmap, gobuster, dirb, burpsuite, curl, wget, netcat, python, strings, file, wireshark, git, docker]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-5a19e5943457
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# Takedown

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-5a19e5943457.json` (`TECH-8B35C160F88B44F5`)
**Source validation:** `imported`

## When to use

- Takedown
- rsa
- Unknown

## Steps

### 1. Task 3 User.txt

Enter the value of user.txt Answer the questions below Enter the value of user.txt <REDACTED_FLAG>*

**Expected:** ┌──(witty㉿kali)-[~] └─$ tac /etc/hosts {target_ip} takedown.thm.local ┌──(witty㉿kali)-[~/Downloads] └─$ nmap -sC -sV takedown.thm.local Starting Nmap 7.93 ( https://nmap.org ) at 2023-06-30 15:49 EDT Nmap scan report for takedown.thm.local ({target_ip}) Host is up (0.20s latency). Not shown: 998 closed tcp ports (conn-refused) PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 3072 1d55623c602eb61c5fb4aefa0aa4a94f (RSA) | 256 

### 2. Task 4 Root.txt

Enter the value of root.txt Answer the questions below Enter the value of root.txt <REDACTED_FLAG>* Documented artifact: webadmin-lowpriv@www-infinity:~$ cd /dev/shm cd /dev/shm webadmin-lowpriv@www-infinity:/dev/shm$ ls ls LICENSE.txt Makefile Module.symvers README.md diamorphine.c diamorphine.h diamorphine.ko diamorphine.mod diamorphine.mod.c diamorphine.mod.o diamorphine.o modules.order webadmin-lowpriv@www-infinity:/dev/shm$ cat README.md cat README.md Diamorphine =========== Diamorphine is a LKM rootkit for Linux Kernels 2.6.x/3.x/4.x/5.x and ARM64 Features -- - When loaded, the module starts invisible; - Hide/unhide any process by sending a signal 31; - Sending a signal 63(to any pid) makes the module become (in)visible; - Sending a signal 64(to any pid) makes the given user become root; - Files or directories starting with the MAGIC_PREFIX become invisible; - Source: https://github.com/m0nad/Diamorphine Install -- Verify if the kernel is 2.6.x/3.x/4.x/5.x

**Expected:** Clone the repository ... Enter the folder ... Compile ... Load the module(as root) ... Then remove the module(as root) ... References -- Wikipedia Rootkit https://en.wikipedia.org/wiki/Rootkit Linux Device Drivers http://lwn.net/Kernel/LDD3/ LKM HACKING https://web.archive.org/web/20140701183221/https://www.thc.org/papers/LKM_HACKING.html Memset's blog http://memset.wordpress.com/ Linux on-the-fly kernel patching without LKM http://phrack.org/issues/58/7.html WRITING A SIMPLE ROOTKIT FOR LINUX h

### 3. Task 4 Root.txt (command 2)

Enter the value of root.txt Answer the questions below Enter the value of root.txt <REDACTED_FLAG>* Documented artifact: Uninstall -- The module starts invisible, to remove you need to make it visible

**Expected:** Clone the repository ... Enter the folder ... Compile ... Load the module(as root) ... Then remove the module(as root) ... References -- Wikipedia Rootkit https://en.wikipedia.org/wiki/Rootkit Linux Device Drivers http://lwn.net/Kernel/LDD3/ LKM HACKING https://web.archive.org/web/20140701183221/https://www.thc.org/papers/LKM_HACKING.html Memset's blog http://memset.wordpress.com/ Linux on-the-fly kernel patching without LKM http://phrack.org/issues/58/7.html WRITING A SIMPLE ROOTKIT FOR LINUX h

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
