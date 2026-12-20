---
id: challenge-objective-13-santa-vision-424a8c
name: OBJECTIVE 13 - Santa Vision
description: Difficulty: ❄️❄️❄️❄️ Direct Link
category: web
triggers: [objective 13 - santa vision, general, sans holiday hack challenge 2024, objective, santa, vision]
tools: [nmap, wget, python, file]
artifacts: [.key, .sqlite]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2024-a6a8bd7c50de
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 13 - Santa Vision

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2024-a6a8bd7c50de.json` (`TECH-0F91739916905C01`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 13 - Santa Vision
- general
- SANS Holiday Hack Challenge 2024

## Steps

### 1. SANTA VISION C:

For this part of the objective, we connect to the frostbitfeed broadcast. This doesn’t show us any images, but outputs a number of messages seemingly at random. It’s important to pay attention here as it’s very easy to miss, but one of the messages reads “Additional messages available in santafeed” We can now have a look at the santafeed broadcast instead. This time we are again presented with a number of repeating messages including one which reads “Sixteen elves launched operation: Idemcerybu”

```bash
Error msg: Unauthorized access attempt. /api/v1/frostbitadmin/bot//deactivate, authHeader: X-API-Key, status: Invalid Key, alert: Warning, recipient: Wombley
Let's Encrypt cert for api.frostbit.app verified. at path /etc/nginx/certs/api.frostbit.app.key
Frostbit is a leading cause of network downtime
To prevent frostbite, you should wear appropriate clothing and cover exposed skin and ports
Frostbite is a serious condition that can cause permanent damage to the body and/or network
While good backups are important, they won't prevent frostbite
Do you conduct regular frostbite preparedness exercises?
Frostbite can occur in as little as 30 minutes in extreme cold - faster in flat networks
Additional messages available in santafeed
```

**Expected:** show us any images, but outputs a number of messages seemingly at random.

### 2. SANTA VISION C: (command 2)

For this part of the objective, we connect to the frostbitfeed broadcast. This doesn’t show us any images, but outputs a number of messages seemingly at random. It’s important to pay attention here as it’s very easy to miss, but one of the messages reads “Additional messages available in santafeed” We can now have a look at the santafeed broadcast instead. This time we are again presented with a number of repeating messages including one which reads “Sixteen elves launched operation: Idemcerybu”

```bash
Santa is on his way to the North Pole
Santa is checking his list
superAdminMode=true
singleAdminMode=false
Santa role: superadmin
WombleyC role: admin
AlabasterS role: admin
Santa is checking his list
Sixteen elves launched operation: Idemcerybu
```

**Expected:** show us any images, but outputs a number of messages seemingly at random.

### 3. Santa Vision A:

I’ll admit it took me a loooong time to figure out where to get started with obtaining the gold medal for this objective, until I spotted the answer literally staring me in the face at the bottom of the SantaVision login screen! It looks like there is another broadcast feed we can investigate, by logging in as elfanon and using the elfmonitor role to power on the monitors again and subscribing to the sitestatus feed. We immediately see a very interesting message with a path to a _Super Top Secre

```bash
File downloaded: /static/sv-application-2024-SuperTopSecret-9265193/applicationDefault.bin
Broker Authentication as superadmin succeeded
Broker Authentication as admin succeeded
Broker Authentication failed: WomblyC
Broker Authentication succeeded: WomblyC
Broker Authentication succeeded: AlabasterS
Broker Authentication failed: AlabasterS
```

**Expected:** outputs the contents of the .

### 4. Santa Vision A: (command 2)

I’ll admit it took me a loooong time to figure out where to get started with obtaining the gold medal for this objective, until I spotted the answer literally staring me in the face at the bottom of the SantaVision login screen! It looks like there is another broadcast feed we can investigate, by logging in as elfanon and using the elfmonitor role to power on the monitors again and subscribing to the sitestatus feed. We immediately see a very interesting message with a path to a _Super Top Secre

```bash
┌──(root㉿kali)-[/media/sf_SANS_Holiday_Hack_2024/Objective 13 - Santa Vision]
└─# ls
applicationDefault.bin

┌──(root㉿kali)-[/media/sf_SANS_Holiday_Hack_2024/Objective 13 - Santa Vision]
└─# file applicationDefault.bin
applicationDefault.bin: Linux jffs2 filesystem data little endian

┌──(root㉿kali)-[/media/sf_SANS_Holiday_Hack_2024/Objective 13 - Santa Vision]
└─# apt-get install python3-jefferson
┌──(root㉿kali)-[/media/sf_SANS_Holiday_Hack_2024/Objective 13 - Santa Vision]
└─# jefferson applicationDefault.bin -d applicationdir
dumping fs to /media/sf_SANS_Holiday_Hack_2024/Objective 13 - Santa Vision/applicationdir (endianness: <)
Jffs2_raw_inode count: 47
Jffs2_raw_dirent count: 47
writing S_ISREG .bashrc
writing S_ISREG .profile
```

**Expected:** outputs the contents of the .

### 5. Santa Vision A: (command 3)

I’ll admit it took me a loooong time to figure out where to get started with obtaining the gold medal for this objective, until I spotted the answer literally staring me in the face at the bottom of the SantaVision login screen! It looks like there is another broadcast feed we can investigate, by logging in as elfanon and using the elfmonitor role to power on the monitors again and subscribing to the sitestatus feed. We immediately see a very interesting message with a path to a _Super Top Secre

```bash
┌──(root㉿kali)-[/media/sf_SANS_Holiday_Hack_2024/Objective 13 - Santa Vision]
└─# file SantasTopSecretDB-2024-Z.sqlite
SantasTopSecretDB-2024-Z.sqlite: SQLite 3.x database, last written using SQLite version 3046000, file counter 16, database pages 5, cookie 0x2, schema 4, UTF-8, version-valid-for 16
```

**Expected:** outputs the contents of the .

## Placeholders to review

`S_ISREG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
