---
id: challenge-red-team-activity-fcfb8e
name: Red Team Activity
description: 1. Red Team Activity 1 2. Red Team Activity 2 3. Red Team Activity 3 4. Red Team Activity 4
category: forensics
triggers: [red team activity, log_analysis, ritsec ctf 2023, red, team, activity]
tools: [file]
artifacts: [.log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-9fc8b144473a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Red Team Activity

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-9fc8b144473a.json` (`TECH-0FC54420739321F4`)
**Source validation:** `imported`

## When to use

- Red Team Activity
- log_analysis
- RITSEC CTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: As you can see, it's the auth.log, which is a Linux log file that stores system authorization information, including user logins and authentication machinsm that were used. In Red Team Activity 1, we found the malicious script is _script2980.sh in /dev/shm/. Now, the challenge's question is asking "repeatedly". Which technique in red teaming is to repeatedly executing something? You guessed! "*Persistence*"! How to implement persistence in Linux? *Cronj

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Red-Team-Activity-3)-[2023.04.01|18:09:30(HKT)]
└> file auth.log
auth.log: ASCII text, with very long lines (1096)
```

### 2. Find the flag (command 2)

In this challenge, we can download a file: As you can see, it's the auth.log, which is a Linux log file that stores system authorization information, including user logins and authentication machinsm that were used. In Red Team Activity 1, we found the malicious script is _script2980.sh in /dev/shm/. Now, the challenge's question is asking "repeatedly". Which technique in red teaming is to repeatedly executing something? You guessed! "*Persistence*"! How to implement persistence in Linux? *Cronj

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Red-Team-Activity-3)-[2023.04.01|18:15:10(HKT)]
└> grep 'crontabs' auth.log
Mar 25 20:56:56 ctf-1 snoopy[14959]: [login:ubuntu ssh:((undefined)) sid:14897 tty:/dev/pts/3 (0/root) uid:root(0)/root(0) cwd:/root]: vim /var/spool/cron/crontabs/root
```

### 3. Find the flag (command 3)

In this challenge, we can download a file: As you can see, it's the auth.log, which is a Linux log file that stores system authorization information, including user logins and authentication machinsm that were used. In Red Team Activity 1, we found the malicious script is _script2980.sh in /dev/shm/. Now, the challenge's question is asking "repeatedly". Which technique in red teaming is to repeatedly executing something? You guessed! "*Persistence*"! How to implement persistence in Linux? *Cronj

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Red-Team-Activity-3)-[2023.04.01|18:10:48(HKT)]
└> echo -n '/var/spool/cron/crontabs/root' | md5sum
c1da8fd57f17c95c731c38ee630f6aea  -
```

## Placeholders to review

`RITSEC`, `HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
