# OBJECTIVE 13 - Santa Vision

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F91739916905C01`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2024
> Original path: OBJECTIVE 13 - Santa Vision.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2024/blob/f597f985f0012ae5d816272109df2042072a0b1c/OBJECTIVE%2013%20-%20Santa%20Vision.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2024
**Difficulty:** 

## Description

Difficulty: ❄️❄️❄️❄️ Direct Link

## Concept

Difficulty: ❄️❄️❄️❄️ Direct Link

## Objective

Difficulty: ❄️❄️❄️❄️ Direct Link

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SANTA VISION C:
- SANTA VISION C: (command 2)
- Santa Vision A:
- Santa Vision A: (command 2)

## Tools

nmap, wget, python, file

## Phases

### analysis: SANTA VISION C:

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

### analysis: SANTA VISION C: (command 2)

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

### analysis: Santa Vision A:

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

### analysis: Santa Vision A: (command 2)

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

### analysis: Santa Vision A: (command 3)

I’ll admit it took me a loooong time to figure out where to get started with obtaining the gold medal for this objective, until I spotted the answer literally staring me in the face at the bottom of the SantaVision login screen! It looks like there is another broadcast feed we can investigate, by logging in as elfanon and using the elfmonitor role to power on the monitors again and subscribing to the sitestatus feed. We immediately see a very interesting message with a path to a _Super Top Secre

```bash
┌──(root㉿kali)-[/media/sf_SANS_Holiday_Hack_2024/Objective 13 - Santa Vision]
└─# file SantasTopSecretDB-2024-Z.sqlite
SantasTopSecretDB-2024-Z.sqlite: SQLite 3.x database, last written using SQLite version 3046000, file counter 16, database pages 5, cookie 0x2, schema 4, UTF-8, version-valid-for 16
```

**Expected:** outputs the contents of the .

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2024`
- Path: `OBJECTIVE 13 - Santa Vision.md`
- Commit: `f597f985f0012ae5d816272109df2042072a0b1c`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2024/blob/f597f985f0012ae5d816272109df2042072a0b1c/OBJECTIVE%2013%20-%20Santa%20Vision.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
