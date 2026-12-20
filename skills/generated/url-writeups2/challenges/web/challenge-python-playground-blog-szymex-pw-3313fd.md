---
id: challenge-python-playground-blog-szymex-pw-3313fd
name: Python Playground @ blog.szymex.pw
description: > Source: https://blog.szymex.pw/thm/pythonplayground.html [Room link](https://tryhackme.com/room/pythonplayground) # Objectives Capture three flags # Steps
category: web
triggers: [python playground blog.szymex.pw, web, python, playground, blog.szymex.pw]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-f0049afad44b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Python Playground @ blog.szymex.pw

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-f0049afad44b.json` (`TECH-9994625ADC192441`)
**Source validation:** `imported`

## When to use

- Python Playground @ blog.szymex.pw
- web

## Steps

### 1. Enumeration

Let’s start with a standard nmap scan: 1 2 3 4 5 6 7 8 9 | Nmap scan report for <IP> PORT STATE SERVICE REASON VERSION 22/tcp open ssh syn-ack OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 80/tcp open http syn-ack Node.js Express framework | http-methods: |_ Supported Methods: GET HEAD POST OPTIONS |_http-title: Python Playground! Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel ---|--- `

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. HTTP

We see an open http server on port 80. After browsing to the site we’re greeted with this page. On this page there are two links: login.html and signup.html Both have the same page on them There is nothing suspicious in the source code so after running a quick gobuster scan with `raft-large-files.txt` we can find admin.html We’re presented with a login page but after checking the source code it is client-side only 1 2 | <script> // I suck at server side code, luckily I know how to make things secure without it - Connor ---|--- ` The script contains two functions (`string_to_int_array` and `int_array_to_text`) and a form handler. Inside the form handler we can see a check for the correct pass

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. RCE

The index page also mentioned a blacklist forbidding people from executing code on the underlying system. After many attempts I figured out that the blocked keywords were: “import “, “eval”, “exec” and “system”. I figured out an overcomplicated way of bypassing it. It revolved around a base64 encoded file being unpacked onto the system and executed with an **import** function. 1 2 3 4 5 6 | f = open("test.py",'w') f.write(__import__("base64").b64decode("<BASE64_FILE>").decode('utf-8')) f.close() p=__import__("os").getcwd() __import__("sys").path.append(p) __import__("test").a() ---|--- ` This approach works but there is a way simpler way to get a shell on the system. Instead of using a space

**Expected:** Section objective confirmed; continue to the next documented step.

### 4. Initial foothold

After getting the reverse shell we are strangely dropped into a root shell 1 2 | # id uid=0(root) gid=0(root) groups=0(root) ---|--- ` Looking around the filesystem we can see the project code in /root/app, flag1 in /root and a weird mount in /mnt/log (we’ll come back to it later). Most of binaries are missing so this is probably not the way which we should use to progress. There are no other flags on this system so it is probably a container of some sorts.

**Expected:** Section objective confirmed; continue to the next documented step.

### 5. User credentials

With the root shell being probably in a container we need to backtrack for a second and figure out the credentials to the admin page as they might be reused for ssh access. The admin “login” site had all the code clientside which makes it easy for us to reverse-engineer it: 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 | function string_to_int_array(str){ const intArr = []; for(let i=0;i<str.length;i++){ const charcode = str.charCodeAt(i); const partA = Math.floor(charcode / 26); const partB = charcode % 26; intArr.push(partA); intArr.push(partB); } return intArr; } function int_array_to_text(int_array){ let txt

**Expected:** Section objective confirmed; continue to the next documented step.

### 6. User shell

With the user credentials we can log in as connor via ssh and grab the 2nd flag 1 2 | connor@pythonplayground:~$ ls flag2.txt ---|--- ` Looking around the system and using linpeas and trying to exploit things didn’t reveal much, doing similar scans on the container also resulted in nothing. Thanks again to [jammy](https://tryhackme.com/p/jammy) for making me realize that the /mnt/log in the container was linked to /var/log on the parent machine just like I suspected earlier. With this in mind we can create a file with suid bit set and execute it afterwards as connor. (This is possible because the root user id is the same across systems) 1 2 3 4 5 6 7 8 9 10 11 | // ON THE CONTAINER # printf

**Expected:** Section objective confirmed; continue to the next documented step.

### 7. Root

As root we can now easily grab the 3rd flag from /root Thanks to: * [deltatemporal](https://tryhackme.com/p/deltatemporal) for creating this room * [jammy](https://tryhackme.com/p/jammy) for the privesc pointers and the easier python revshell method * you for reading. Hope you learned something :)

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
