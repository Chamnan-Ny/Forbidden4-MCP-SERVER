---
id: challenge-tryhackme-misguided-ghosts-99bd17
name: TryHackMe - Misguided Ghosts
description: > Source: https://bobloblaw321.wixsite.com/website/post/tryhackme-misguided-ghosts * [All Posts](https://bobloblaw321.wixsite.com/website) Search # TryHackMe - Misguided Ghosts bobloblaw321 Aug 28, 2020 7 min read Updated: Mar 13, 2021 This post will detail the intended path to root the box Misguided Ghosts on TryHackMe: [_https://tryhackme.com/room/misguidedghosts_](https://tryhackme.com/room/misguidedghosts) This room was co-created by [_JakeDoesSec_](https://www.jake-ruston.com) and myself and was a ton of fun! If you're more of a visual learner, jake has his walkthrough [_here_](https://ww
category: web
triggers: [tryhackme - misguided ghosts, tryhackme, web, misguided, ghosts]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-90508bbaf053
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe - Misguided Ghosts

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-90508bbaf053.json` (`TECH-F568DDE37B689B03`)
**Source validation:** `imported`

## When to use

- TryHackMe - Misguided Ghosts
- TryHackMe
- web

## Steps

### 1. **Scanning and Enumeration**

As always, we begin with enumerating the machine ports and services. I use my personal script to obtain the ports with [_Threader3000_](https://github.com/dievus/threader3000) and then scan the open ones with nmap (although I believe the latest Threader3000 now feeds the open ports into nmap for you) nmap -T4 {ip} -p21,22 -A -Pn _Port 22 - ssh_ Even though ssh is open, I leave that alone for now as I probably won't be able to exploit it. _Port 21 - ftp_ The only other port open on the machine is a port hosting FTP, which is also allowing anonymous login. Logging in anonymously we see this: ftp {ip} prompt off mget *.* Once we are logged in anonymously, we can see there are 3 files inside, so

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. **Vulnerable WebApp**

Navigating out to the newly opened port on 8080 we are greeted with this: If we look a bit closer at the nmap scan, we can see that the site is actually using ssl, so we need to prepend "https" when navigating to it: With that, we're greeted with a home page. Nothing useful seems to be on it or in the source code, so the next step is to directory bust: gobuster dir -t 50 -k -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -u [_https://10.10.85.153_](https://10.10.85.153) _:8080_ -k 2>/dev/null Using gobuster (with the -k flag to ignore ssl verification) we see that there's a login page: Again, we have no information to go off of, so really the only possible thing we might gain

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. **Docker Escape**

Once we have our reverse shell, the first thing I notice is all the docker documentation, telling us we're in a docker container. Looking around the docker container, I find Zac's directory, which contains an rsa private key and a note: Based off the note left behind, I'm led to believe the key has been ciphered with a vigenere cipher. I was able to determine this by researching 'cipher with key' as was given to us in the note: We now know it's reversible by finding the proper key. After researching different rsa private keys on Google, I notice that they all have the same header: I'm only showing one to save space, but if you research further you will see all RSA Private Keys begin with 'MI

**Expected:** Section objective confirmed; continue to the next documented step.

### 4. **Pivot to User & Flag Retrieval**

Once on the machine as Zac, we don't yet have the permission to read the user flag. So we need to pivot to a different user . The only other user on the machine is 'Hayley'. Doing some manual enumeration, one thing I notice is that there is an internal port 139 open on the machine, as well as port 445: This indicates that there's an internally facing SMB client being run. To access the share being hosted on there I set up a port forward from my attacker machine: sudo ssh -L 445:localhost:445 zac@{ip} -i id_rsa Once I have the SMB service forwarded to my local machine, I enumerate and find there's another note as well as a list of what appear to be passwords: Brute forcing SSH with these pass

**Expected:** Section objective confirmed; continue to the next documented step.

### 5. **Privilege Escalation to Root**

Once we are on the box as hayley, we again should do some manual enumeration and looking around. In the process of this, we see there's an interesting process running: ps aux Doing some research, I was able to find that if this tmux session is attached to a socket that the user has write privileges to, we will be able to hijack the session. Checking the permissions, we see that the group that owns the socket has read/write permissions to it. My current user, hayley, is part of the group Paramore! Using this information, we can hijack the tmux session: tmux -S .details Checking our privileges inside the tmux session we just hijacked: We are now root and can retrieve the root flag!

**Expected:** Section objective confirmed; continue to the next documented step.

### 6. **Bonus**

That's all for now, Jake and I hope you had fun completing this box. It wasn't easy, so congrats if you made it through! If there are any questions or feedback at all on either the walkthrough, the box itself, or anything at all, feel free to reach out to me or Jake on the THM website or their discord under the names B10b#9228 and @jakeyee#3919 That's it! Thanks for reading :)

**Expected:** Section objective confirmed; continue to the next documented step.

### 7. Recent Posts

[See All](https://bobloblaw321.wixsite.com/website/blank) [](https://bobloblaw321.wixsite.com/website/post/the-making-of-a-vulnerable-machine-blob-blog) [The Making of a Vulnerable Machine (Blob Blog)](https://bobloblaw321.wixsite.com/website/post/the-making-of-a-vulnerable-machine-blob-blog) [](https://bobloblaw321.wixsite.com/website/post/tryhackme-smag-grotto) [TryHackMe - Smag Grotto](https://bobloblaw321.wixsite.com/website/post/tryhackme-smag-grotto) [](https://bobloblaw321.wixsite.com/website/post/tryhackme-blob-blog) [TryHackMe - Blob Blog](https://bobloblaw321.wixsite.com/website/post/tryhackme-blob-blog)

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
