---
id: challenge-wip-sunset-dawn-2-f8db6e
name: WIP: Sunset: Dawn 2
description: Doing a nmap scan revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest. The website contained a standard banner, and a download like: I downloaded the dawn.zip, which contained a windows executable dawn.exe plus a readme.txt containing:
category: misc
triggers: [wip sunset dawn 2, networking, unknown, wip, sunset, dawn]
tools: [nmap, nikto]
artifacts: [.zip, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-15b13f79ac5e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# WIP: Sunset: Dawn 2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-15b13f79ac5e.json` (`TECH-96DFB2DF0BA099CB`)
**Source validation:** `imported`

## When to use

- WIP: Sunset: Dawn 2
- networking
- Unknown

## Steps

### 1. Recon

Doing a nmap scan revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest. The website contained a standard banner, and a download like: I downloaded the dawn.zip, which contained a windows executable dawn.exe plus a readme.txt containing:

```bash
nmap -p- {target_ip}
Starting Nmap 7.80 ( https://nmap.org ) at 2020-03-18 17:37 EDT
mass_dns: warning: Unable to determine any DNS servers. Reverse DNS is disabled. Try using --system-dns or specify valid servers with --dns-servers
Nmap scan report for {target_ip}
Host is up (0.0021s latency).
Not shown: 65532 closed ports
PORT     STATE SERVICE
80/tcp   open  http
1435/tcp open  ibm-cics
1985/tcp open  hsrp

Nmap done: 1 IP address (1 host up) scanned in 7.70 seconds
```

**Expected:** revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest.

### 2. Recon (command 2)

Doing a nmap scan revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest. The website contained a standard banner, and a download like: I downloaded the dawn.zip, which contained a windows executable dawn.exe plus a readme.txt containing: Documented artifact: Website currently under construction, try again later. In case you are suffering from any kind of inconvenience with your device provided by the corporation please contact with IT support as soon as possible, however, if you are not affiliated by any means with "Non-Existent Corporation and Associates" (NECA) LEAVE THIS SITE RIGHT NOW. News: Due the last breach that the organization has suffered from and yet no explanation for such attempt of disruption was compiled; NECA has come to a solution, which was to close all services and unite them in once, therefore, creating the "Dawn" server. It can be downloaded from here. A client is currently under development. The camera feeds have been s

**Expected:** revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest.

### 3. Recon (command 3)

Doing a nmap scan revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest. The website contained a standard banner, and a download like: I downloaded the dawn.zip, which contained a windows executable dawn.exe plus a readme.txt containing: Documented artifact: DAWN Multi Server - Version 1.1 Important: Due the lack of implementation of the Dawn client, many issues may be experienced, such as the message not being delivered. In order to make sure the connection is finished and the message well received, send a NULL-byte at the ending of your message. Also, the service may crash after several requests. Sorry for the inconvenience!

**Expected:** revealed 80 and two non-standard ports: A deep scan, nikto etc didn't reveal anything of interest.

## Placeholders to review

`EDT`, `PORT`, `STATE`, `SERVICE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
