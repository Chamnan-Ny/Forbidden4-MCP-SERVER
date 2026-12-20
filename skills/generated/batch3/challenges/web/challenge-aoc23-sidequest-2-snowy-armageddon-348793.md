---
id: challenge-aoc23-sidequest-2-snowy-armageddon-348793
name: AoC23 Sidequest 2: Snowy ARMageddon
description: The Yeti told us to be stealthy, so let's keep the scan simple: Port 50628 and Port 8080 are open. Port 50628 closes if we aren't sneaky enough, let's check that one out first.
category: web
triggers: [aoc23 sidequest 2 snowy armageddon, sql_injection, tryhackme, aoc23, sidequest, snowy, armageddon]
tools: [nmap, dirb, burpsuite, netcat]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: gh05t-1337-ctf-writeups-3944f9428523
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# AoC23 Sidequest 2: Snowy ARMageddon

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `gh05t-1337-ctf-writeups-3944f9428523.json` (`TECH-A6A5F049CB5B1F62`)
**Source validation:** `imported`

## When to use

- AoC23 Sidequest 2: Snowy ARMageddon
- sql_injection
- TryHackMe

## Steps

### 1. Part 0: NMAP Scan

The Yeti told us to be stealthy, so let's keep the scan simple: Port 50628 and Port 8080 are open. Port 50628 closes if we aren't sneaky enough, let's check that one out first.

```bash
nmap -p- IP_ADDRESS
```

### 2. Part 1: Port 50628

When opening IP_ADDRESS:50628 in a browser, we see it's an interface for an IP cam. When googling that cam up, we see it might be vulnerable to a bufferoverflow. I found an interesting perl script called ipcam_exploit.pl in this video: . Let's use it as shown in the video: We get our first shell! After a bit of searching, we find the cams username and password in /etc/webs/umconfig.txt. After using these to log into the cams website, we get our first flag! The yetikey will probably be on port 80

```bash
perl ipcam_exploit.pl | nc IP_ADDRESS 50628
```

**Expected:** we see it's an interface for an IP cam.

### 3. Part 1: Port 50628 (command 2)

When opening IP_ADDRESS:50628 in a browser, we see it's an interface for an IP cam. When googling that cam up, we see it might be vulnerable to a bufferoverflow. I found an interesting perl script called ipcam_exploit.pl in this video: . Let's use it as shown in the video: We get our first shell! After a bit of searching, we find the cams username and password in /etc/webs/umconfig.txt. After using these to log into the cams website, we get our first flag! The yetikey will probably be on port 80

```bash
telnet IP_ADDRESS
```

**Expected:** we see it's an interface for an IP cam.

### 4. Part 2: Port 8080

After some enumeration of this page (for example using dirb), we find the page IP_ADDRESS:8080/login.php/. From the image we found on the IP cam, and the text on the challenges TryHackMe page, we know that detective Frosteau is working on the case. So let's use Frosteau as username. We don't know a password for this, and brute-forcing is no help. So, let's try SQLi. The usual stuff like ' OR 1=1 isn't doing anything. Maybe the database behind this is not a usual SQL database, but a NoSQL databas Documented artifact: username=Frosteau&password[$ne]=asdf

## Placeholders to review

`IP_ADDRESS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
