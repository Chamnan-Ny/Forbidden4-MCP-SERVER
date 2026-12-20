# Surfer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CF66EC14538BA496`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/Surfer/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Surfer/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Welcome to my another writeup! In this TryHackMe Surfer room, you'll learn: Server-Side Request Forgery (SSRF), which you can access something internal or a web server that under the attacker's control! Without further ado, let's dive in.

## Concept

Welcome to my another writeup! In this TryHackMe Surfer room, you'll learn: Server-Side Request Forgery (SSRF), which you can access something internal or a web server that under the attacker's control! Without further ado, let's dive in.

## Objective

Reproduce the documented solution for Surfer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Service Enumeration
- HTTP on Port 80
- HTTP on Port 80 (command 2)

## Tools

burpsuite, curl, dig

## Phases

### analysis: Background

Surf some internal webpages to find the flag! Difficulty: Medium Overall difficulty for me: Very easy

Documented artifact:
Woah, check out this radical app! Isn't it narly dude? We've been surfing through some webpages and we want to get you on board too! They said this application has some functionality that is only available for internal usage -- but if you catch the right wave, you can probably find the sweet stuff!

Access this challenge by deploying both the vulnerable machine by pressing the green "Start Machine" button located within this task, and the TryHackMe AttackBox by pressing the "Start AttackBox" button located at the top-right of the page.

Navigate to the following URL using the AttackBox: HTTP://MACHINE_IP

Check out similar content on TryHackMe:

-   SSRF (https://tryhackme.com/room/ssrfqi)

### enumeration: Service Enumeration

As usual, scan the machine for open ports via rustscan! Rustscan: According to rustscan result, we have 2 ports are opened: Open Ports | Service 22 | OpenSSH 8.2p1 Ubuntu 80 | Apache 2.4.38 ((Debian))

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Surfer]
└─# export RHOSTS={target_ip} 
                                                                                                           
┌──(root🌸siunam)-[~/ctf/thm/ctf/Surfer]
└─# rustscan --ulimit 5000 -t 2000 --range=1-65535 $RHOSTS -- -sC -sV -oN rustscan/rustscan.txt
[...]
PORT   STATE SERVICE REASON         VERSION
22/tcp open  ssh     syn-ack ttl 63 OpenSSH 8.2p1 Ubuntu 4ubuntu0.4 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   3072 12fa8cf967bcc4b0f9cfe4fb51513700 (RSA)
| ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQDGk2LPYFFWDRFPsdnk1k0eElzrMcZJ5bkX76r96vjIWYRe+WStDMNNlPuamTAE4rROMucywLIvG/jwVFAYCjp5ByD8OLe7ZPl5gX4NfDxgEaYH3JkrmM1hXlSb4jVcp7KfOnUyxqP5QN8lHnE5GIWgPFR1W+s+rfGS7mvUSeG4ULdqkhurF2KaYW28KDuasqrOP+b+6mnhYpA3Caqif9Rb2SH/gjzIxcidzT+EXKYRXu0tf6dyVeeiYpvkf5wh3X6VSK/MxuEVpXXy2yX+AE+7c5vnPO8wQE/qvt9hL/vsXaVI8er/brUUJar0X+FjdGK5Cs/UOB53mm7aya9w71GCf8zTHPq+WaoOan706ioYsQOlQ/kH2iDxGF6AHADwwUBhdvlTjrO3QdLnEDLAmHmRr8B37KANgaaupDz2ht2QlKNYVtt

### analysis: HTTP on Port 80

Adding a domain to /etc/hosts: (Optional, but it's a good practice to do so.) robots.txt: Found an disallowed entry in /backup/. /backup/chat.txt: When I reach to http://surfer.thm/, it redirects me to /login.php: And armed with above information from the /backup/chat.txt, the login credentials is: Username: admin Password: <REDACTED_SECRET> I'm in! Let's dig deeper on this page! In the Hosting Server Information section, we can see that the server ip is {target_ip}, which is a container IP. In the Recent Ac

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/Surfer]
└─# curl http://surfer.thm/robots.txt    
User-Agent: *
Disallow: /backup/chat.txt

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Surfer]
└─# echo "$RHOSTS surfer.thm" | tee -a /etc/hosts

### analysis: HTTP on Port 80 (command 2)

Adding a domain to /etc/hosts: (Optional, but it's a good practice to do so.) robots.txt: Found an disallowed entry in /backup/. /backup/chat.txt: When I reach to http://surfer.thm/, it redirects me to /login.php: And armed with above information from the /backup/chat.txt, the login credentials is: Username: admin Password: <REDACTED_SECRET> I'm in! Let's dig deeper on this page! In the Hosting Server Information section, we can see that the server ip is {target_ip}, which is a container IP. In the Recent Ac

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/Surfer]
└─# curl http://surfer.thm/backup/chat.txt

Admin: I have finished setting up the new export2pdf tool.
Kate: Thanks, we will require daily system reports in pdf format.
Admin: Yes, I am updated about that.
Kate: Have you finished adding the internal server.
Admin: Yes, it should be serving flag from now.
Kate: Also Don't forget to change the creds, plz stop using your username as password.
Kate: Hello.. ?

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Surfer]
└─# echo "$RHOSTS surfer.thm" | tee -a /etc/hosts

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/Surfer/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Surfer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
