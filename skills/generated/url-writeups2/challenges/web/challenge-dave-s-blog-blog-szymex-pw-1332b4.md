---
id: challenge-dave-s-blog-blog-szymex-pw-1332b4
name: Dave's Blog @ blog.szymex.pw
description: > Source: https://blog.szymex.pw/thm/davesblog.html [Room link](https://tryhackme.com/room/davesblog) # Summary This room mostly involves nosql injection and binary exploitation. Here you need to gain access to an admin account, gain a shell via an eval call on the backend and finally gain a root shell with the help of binary exploitation. # Objectives Capture five flags from the machine # Steps
category: web
triggers: [dave s blog blog.szymex.pw, web, dave, blog, blog.szymex.pw]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-c5b3cb448fa2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Dave's Blog @ blog.szymex.pw

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-c5b3cb448fa2.json` (`TECH-C86F16D9BE5455B8`)
**Source validation:** `imported`

## When to use

- Dave's Blog @ blog.szymex.pw
- web

## Steps

### 1. Enumeration

Let’s start with a nmap scan 1 2 3 4 5 6 7 8 9 10 11 12 13 14 | Nmap scan report for <IP> PORT STATE SERVICE REASON VERSION 22/tcp open ssh syn-ack OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 80/tcp open http syn-ack nginx 1.14.0 (Ubuntu) | http-robots.txt: 1 disallowed entry |_/admin |_http-title: Dave's Blog 3000/tcp open http syn-ack Node.js (Express middleware) | http-robots.txt: 1 disallowed entry |_/admin |_http-title: Dave's Blog Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel ---|--- ` We see a SSH port open (useless to us right now) and two HTTP ports (they are the same, 3000 is proxied to 80)

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. HTTP

When we visit the page we’re greeted with a simple page that apparently is a blog. Our nmap scan told us that there is one entry in robots.txt: “/admin” After visiting that site we’re prompted for a login The blog post said something about the blog being built with a NoSQL database so with that in mind we have to prepare a NoSQL payload. Our scan also said that the site is built with NodeJS and a common NoSQL database that is used with node is MongoDB so we can safely assume that’s the one used here. ### NoSQL injection On the login page we can find a clue in the source code. 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 | document.querySelector('form').onsubmit = (e) => { /*e.preventDefault(); con

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. Shell

Now that we have a shell we can check who and where we are 1 2 3 4 | $ id uid=1000(dave) gid=1000(dave) groups=1000(dave) $ pwd /home/dave/blog ---|--- ` In the home directory we can find the blog dir, a startup script and our first flag (2nd on the site) 1 2 3 4 | dave@daves-blog:~$ ls blog startup.sh user.txt ---|--- ` When going through the code of the blog we can find an interesting directory called “models”. It contains files that define structures in the Mongo database. We can see models for a post, user and a third object called “whatCouldThisBe” 1 2 | dave@daves-blog:~/blog/models$ ls post.js user.js whatCouldThisBe.js ---|--- ` ### Browsing the DB With this in mind we can try to acc

**Expected:** Section objective confirmed; continue to the next documented step.

### 4. Privesc

### 4th flag If we check our sudo permissions we can see that we can run a “uid_checker” binary. When running it nothing seems weird 1 2 3 4 5 6 7 8 9 10 | dave@daves-blog:/$ sudo /uid_checker Welcome to the UID checker! Enter 1 to check your UID or enter 2 to check your GID 1 Your UID is: 0 dave@daves-blog:/$ sudo /uid_checker Welcome to the UID checker! Enter 1 to check your UID or enter 2 to check your GID 2 Your GID is: 0 ---|--- ` After downloading the binary locally and checking it with strings we can find our 4th flag. 1 2 3 4 | » strings uid_checker Your GID is: %d <REDACTED_FLAG> Wow! You found the secret function! I still need to finish it.. ---|--- ` ### Buffer overflow The room t

**Expected:** Section objective confirmed; continue to the next documented step.

### 5. Root

After running the exploit we can see the last root flag in the /root dir 1 2 3 | # cd /root # ls root.txt setup.sh ---|--- ` Thanks to: * [jammy](https://tryhackme.com/p/jammy) for creating this room * you for reading. Hope you learned something :)

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
