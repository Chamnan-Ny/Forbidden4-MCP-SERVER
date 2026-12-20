# T2: Yin and Yang

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-019CD4DBBC0EB00A`
> Repository: Gh05t-1337/CTF-Writeups
> Original path: TryHackMe/AoC24 Sidequest/T2 Yin and Yang/README.md
> Source: https://github.com/Gh05t-1337/CTF-Writeups/blob/4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3/TryHackMe/AoC24%20Sidequest/T2%20Yin%20and%20Yang/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** TryHackMe
**Difficulty:** 

## Description

We start by doing an nmap scan. a quick scan shows no open ports, so we have to scan all ports:

## Concept

We start by doing an nmap scan. a quick scan shows no open ports, so we have to scan all ports:

## Objective

Reproduce the documented solution for T2: Yin and Yang and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SSH into Yin and Yang
- Connecting Yin and Yang
- So, they're communicating... Now what?

## Tools

nmap, python, file

## Phases

### analysis: SSH into Yin and Yang

We start by doing an nmap scan. a quick scan shows no open ports, so we have to scan all ports:

```bash
nmap -T4 -p- [IP-ADDRESS] -vv
```

### analysis: Connecting Yin and Yang

We now need to get Yin and Yang to communicate using the language of turtle robots. Here's a useful tutorial on that: https://wiki.ros.org/ROS/Tutorials/MultipleMachines. But before doing any of that, let's see if there's anything we can run with sudo: For Yin and Yang to talk to each other, we need to run roscore on one of them (using the start-[yin/yang].sh script), and let both scripts talk over that ROS Master. If we run the start-yin.sh script, and then start the yin and yang scripts with s

```bash
sudo -l
```

### analysis: So, they're communicating... Now what?

yin.txt and yang.txt are empty, so we still don't have any flags. But one thing we get is a private RSA key: we can do rostopic echo /messagebus on yin and it outputs yang's messages. a part of each message is an RSA key. It's time to look at what yin.sh and yang.sh are actually doing. if we run ps aux|grep yin on yin, we see a python script called /catkin_ws/src/yin/scripts/runyin.py running (same to yang, just different name). This is what's doing the communication. After taking a look at both

```bash
python3 fake-runyin.py
```

**Expected:** outputs yang's messages.

## Source

- Repository: `Gh05t-1337/CTF-Writeups`
- Path: `TryHackMe/AoC24 Sidequest/T2 Yin and Yang/README.md`
- Commit: `4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3`
- URL: https://github.com/Gh05t-1337/CTF-Writeups/blob/4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3/TryHackMe/AoC24%20Sidequest/T2%20Yin%20and%20Yang/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
