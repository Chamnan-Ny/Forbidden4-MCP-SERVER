---
id: challenge-t2-yin-and-yang-70328b
name: T2: Yin and Yang
description: We start by doing an nmap scan. a quick scan shows no open ports, so we have to scan all ports:
category: crypto
triggers: [t2 yin and yang, rsa, tryhackme, yin, yang]
tools: [nmap, python, file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: gh05t-1337-ctf-writeups-168a7da77e69
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# T2: Yin and Yang

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `gh05t-1337-ctf-writeups-168a7da77e69.json` (`TECH-019CD4DBBC0EB00A`)
**Source validation:** `imported`

## When to use

- T2: Yin and Yang
- rsa
- TryHackMe

## Steps

### 1. SSH into Yin and Yang

We start by doing an nmap scan. a quick scan shows no open ports, so we have to scan all ports:

```bash
nmap -T4 -p- [IP-ADDRESS] -vv
```

### 2. Connecting Yin and Yang

We now need to get Yin and Yang to communicate using the language of turtle robots. Here's a useful tutorial on that: https://wiki.ros.org/ROS/Tutorials/MultipleMachines. But before doing any of that, let's see if there's anything we can run with sudo: For Yin and Yang to talk to each other, we need to run roscore on one of them (using the start-[yin/yang].sh script), and let both scripts talk over that ROS Master. If we run the start-yin.sh script, and then start the yin and yang scripts with s

```bash
sudo -l
```

### 3. So, they're communicating... Now what?

yin.txt and yang.txt are empty, so we still don't have any flags. But one thing we get is a private RSA key: we can do rostopic echo /messagebus on yin and it outputs yang's messages. a part of each message is an RSA key. It's time to look at what yin.sh and yang.sh are actually doing. if we run ps aux|grep yin on yin, we see a python script called /catkin_ws/src/yin/scripts/runyin.py running (same to yang, just different name). This is what's doing the communication. After taking a look at both

```bash
python3 fake-runyin.py
```

**Expected:** outputs yang's messages.

## Placeholders to review

`ADDRESS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
