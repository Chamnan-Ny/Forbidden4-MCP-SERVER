---
id: challenge-year-of-the-dog-write-up-muirlandoracle-blog-c8ce45
name: Year of the Dog -- Write-up | MuirlandOracle | Blog
description: > Source: https://muirlandoracle.co.uk/2020/09/04/year-of-the-dog-write-up/ * * * **TryHackMe Challenge Link:** <https://tryhackme.com/room/yearofthedog> * * * **Contents** 1 Enumeration 1.1 Website 2 SQLi 3 Foothold — www-data 4 Privilege Escalation 4.1 Gitea * * * Another room, another write-up. Year of the Dog is the next box in my New Year series, following on from the Year of the Pig. As with Year of the Pig, this box is designed vaguely with preparation for a certain exam in mind; however, this box requires knowledge slightly in excess of what is offered by the training material for said
category: web
triggers: [year of the dog -- write-up muirlandoracle blog, tryhackme, web, year, dog, write-up, muirlandoracle, blog]
tools: [curl]
artifacts: [.png, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-19bd5209cdbe
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Year of the Dog -- Write-up | MuirlandOracle | Blog

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-19bd5209cdbe.json` (`TECH-A47931AD1CC61477`)
**Source validation:** `imported`

## When to use

- Year of the Dog -- Write-up | MuirlandOracle | Blog
- TryHackMe
- web

## Steps

### 1. Enumeration

Where else could we start, other than with enumeration? Let’s get a basic `nmap` scan up and running against the target. I’ve added the box IP into my `/etc/hosts` file as `yotd.thm`, however, this step is not necessary for the completion of the box. nmap -p- -vv <MACHINE-IP> -oG initial-scan PORT STATE SERVICE REASON 22/tcp open ssh syn-ack ttl 63 80/tcp open http syn-ack ttl 63 Initial Scan results From this we can assume that we’re dealing with SSH on port 22, and a webserver on port 80, but let’s just perform a service scan on these ports to confirm: nmap -sV -sC -vv -p 22,80 <MACHINE-IP> -oN common-scan PORT STATE SERVICE REASON VERSION 22/tcp open ssh syn-ack ttl 63 OpenSSH 7.6p1 Ubunt

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. SQLi

We know that we’re dealing with a MySQL server, so let’s try getting the version: <VALUE>' union select 1, @@version-- - [](https://muirlandoracle.co.uk/wp-content/uploads/2020/09/image-23.png)Getting the MySQL Version Through experimenting with the UNION query, we can tell that the number of columns required is two (see the [TryHackMe SQLi room](https://tryhackme.com/room/sqlibasics) for more details). Selecting the MySQL version in each of these in turn, we find that the second column will show us the output of the `@@version` command. Awesome. Let’s enumerate this database: <VALUE>' union select 1, table_name FROM information_schema.tables-- - Getting the table names This shows us that th

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. Foothold — `www-data`

Before we start looking for a privesc, it’s worth noting that in the `ifconfig` screenshot above, there was a docker IP address — however, the assigned TryHackMe network address (`10.10.124.173` for me) is also there. This indicates that we’re on the host machine, however, looking for docker containers would be a good idea. Looking around the machine we see that there is a user called Dylan on the box. In `/home/dylan` there are two files: `user.txt` and `work_analysis`. We can’t read `user.txt`, but we can read the `work_analysis` file: [](https://muirlandoracle.co.uk/wp-content/uploads/2020/09/image-29.png)Screenshot of the contents of files in `/home/dylan` www-data@year-of-the-dog:/home/

**Expected:** Section objective confirmed; continue to the next documented step.

### 4. Privilege Escalation

We have successfully logged in as Dylan over SSH, so let’s grab the contents of `user.txt`: [](https://muirlandoracle.co.uk/wp-content/uploads/2020/09/image-31.png)Screenshot of `user.txt` Right, let’s go for the privesc. Looking at the open ports, we see that port 3000 is open internally: ss -tulwn [](https://muirlandoracle.co.uk/wp-content/uploads/2020/09/image-32.png)`ss -tulwn` Let’s try accessing this. We could do this in a variety of different ways, but for simplicity’s sake, I’m going to use the `socat` binary I uploaded earlier: /tmp/socat tcp-l:8080,fork,reuseaddr tcp:127.0.0.1:3000 & This will forward our traffic from port 8080 to port 3000 of the remote machine, backgrounding the

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
