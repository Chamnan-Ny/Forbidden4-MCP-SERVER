---
id: challenge-tryhackme-second-dfaa36
name: TryHackMe Second
description: > Source: https://readysetexploit.gitlab.io/home/thm/second/ **[**Home**](https://readysetexploit.gitlab.io/home/)**[☕ **Buy Me Coffee**](https://www.buymeacoffee.com/hadrian3689)
category: web
triggers: [tryhackme second, web, tryhackme, second]
tools: [curl]
artifacts: [.png, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-ec60567fee28
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe Second

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-ec60567fee28.json` (`TECH-B1477D4F36782499`)
**Source validation:** `imported`

## When to use

- TryHackMe Second
- web

## Steps

### 1. **TryHackMe Second**

![Image 1: Second Logo](https://readysetexploit.gitlab.io/home/assets/images/thm/second/logo.png)

**Expected:** Section objective confirmed.

### 2. Intro

Second is a [TryHackMe](https://tryhackme.com/) room I created in which we find a website that is vulnerable to [Second Order SQL Injection](https://afourtech.com/what-is-a-second-order-sql-injection/). This allows us to extract credentials which gives us initial access to the machine. We then find an internal website that is vulnerable to [Server Side Template Injection](https://portswigger.net/web-security/server-side-template-injection), which allows us to move laterally to another user. This user has write access to the hosts file on the machine which we utilize to capture a login request. Lucky for us, the password for the login request happens also be the root password, giving us compl

**Expected:** Section objective confirmed.

### 3. Nmap

We are going start by looking for open ports using [Nmap](https://nmap.org/) with the command sudo nmap -v --min-rate 10000 <Target's IP address> -p- | grep open ![Image 2: quicknmap](https://readysetexploit.gitlab.io/home/assets/images/thm/second/quicknmap.png) And we have two open ports: 1. Port 22 2. Port 8000 We can now do a full Nmap scan with the command sudo nmap -v -sVC -oN nmap.txt <Target's IP address> -p 22,8000 ![Image 3: nmapstart](https://readysetexploit.gitlab.io/home/assets/images/thm/second/nmapstart.png) ![Image 4: nmapresults](https://readysetexploit.gitlab.io/home/assets/images/thm/second/nmapresults.png) And now we have a bit more information on those ports: 1. Port 22 i

**Expected:** Section objective confirmed.

### 4. Order

The next steps can be done manually or with scripting. I am going to show the scripting route because I personally think it is less tedious. Otherwise, you have to register, login, and then submit the text box to get the desirec results. I will be showing the effective payloads that get us there. The first thing to do is to enumerate the databases with the payload ' union select 1,(select group_concat(SCHEMA_NAME,\"\r\n\") from Information_Schema.SCHEMATA),3,4-- - ![Image 16: payload1](https://readysetexploit.gitlab.io/home/assets/images/thm/second/payload1.png) The script is essentially the same as the one prior, we can just print the word counter page. But I am going to use some regular ex

**Expected:** Section objective confirmed.

### 5. Templates

We see that there is another user on this machine: ![Image 25: hazeluser](https://readysetexploit.gitlab.io/home/assets/images/thm/second/hazeluser.png) Enumerating through the machine, we find another site project in the /opt directory: ![Image 26: 2ndproject](https://readysetexploit.gitlab.io/home/assets/images/thm/second/2ndproject.png) ![Image 27: newsite1](https://readysetexploit.gitlab.io/home/assets/images/thm/second/newsite1.png) This project only runs on localhost on port 5000 ![Image 28: newsite2](https://readysetexploit.gitlab.io/home/assets/images/thm/second/newsite2.png) Reviewing the code shows that there is a SSTI vulnerabilit because the /login route does not properly use the

**Expected:** Section objective confirmed.

### 6. Shark

There is a message from smokey on our home directory: ![Image 46: note](https://readysetexploit.gitlab.io/home/assets/images/thm/second/note.png) Smokey is telling Hazel that they will be login in to the PHP site to check on the progress of the site. We can check the Apache configuration files located in the /etc/apache2/sites-available/ directory and see one that stands out: ![Image 47: conf1](https://readysetexploit.gitlab.io/home/assets/images/thm/second/conf1.png) ![Image 48: conf2](https://readysetexploit.gitlab.io/home/assets/images/thm/second/conf2.png) We see that the site is running on localhost using port 8080. Using a tool like [Linpeas](https://github.com/carlospolop/PEASS-ng) we

**Expected:** Section objective confirmed.

### 7. Conclusion

I really enjoyed creating this machine. It was not only tough but fun and I learned a lot throughout the process. I wanted to create a challenge to really highlight Second Order SQL Injection and Second Order SSTI. I wanted to simulate the capturing of credentials and I wanted to make it make sense with access control lists and editing the host file. I hope you enjoyed this room and the write-up!

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
