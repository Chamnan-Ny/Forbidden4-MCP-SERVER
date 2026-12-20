# Linux Enumeration Cheatsheet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E8C967411F6DFDA`
> Repository: momenbasel/htb-writeups
> Original path: resources/cheatsheets/linux-enumeration.md
> Source: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/resources/cheatsheets/linux-enumeration.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Hack The Box
**Difficulty:** 

## Description

Public hack the box write-up for Linux Enumeration Cheatsheet.

## Concept

Public hack the box write-up for Linux Enumeration Cheatsheet.

## Objective

Reproduce the documented solution for Linux Enumeration Cheatsheet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

curl, file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
# OS and kernel
uname -a
cat /etc/os-release
cat /etc/issue
hostnamectl

# Architecture
arch
uname -m

# Kernel version (for exploit research)
uname -r
cat /proc/version
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
# Current user
id
whoami

# All users
cat /etc/passwd
cat /etc/passwd | grep -v nologin | grep -v false

# Groups
cat /etc/group
groups

# Logged in users
w
who
last

# Sudo privileges
sudo -l

# Password hashes (if readable)
cat /etc/shadow
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
# Interfaces
ip a
ifconfig

# Routes
ip route
route -n

# Connections
ss -tulnp
netstat -tulnp

# ARP table
arp -a
ip neigh

# DNS
cat /etc/resolv.conf
cat /etc/hosts

# Firewall rules
iptables -L -n -v
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
# Running processes
ps aux
ps -ef

# Process tree
ps auxf
pstree

# Services
systemctl list-units --type=service --state=running
service --status-all

# Cron jobs
crontab -l
ls -la /etc/cron*
cat /etc/crontab
ls -la /var/spool/cron/crontabs/

# Timers
systemctl list-timers
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
# SUID binaries
find / -perm -4000 -type f 2>/dev/null

# SGID binaries
find / -perm -2000 -type f 2>/dev/null

# Both
find / -perm -6000 -type f 2>/dev/null

# Capabilities
getcap -r / 2>/dev/null

# Writable files
find / -writable -type f 2>/dev/null | grep -v proc
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
# Mounted filesystems
mount
df -h
cat /etc/fstab

# Find interesting files
find / -name "*.conf" -type f 2>/dev/null
find / -name "*.config" -type f 2>/dev/null
find / -name "*.db" -type f 2>/dev/null
find / -name "*.sqlite" -type f 2>/dev/null
find / -name "*.bak" -type f 2>/dev/null
find / -name "*.old" -type f 2>/dev/null
find / -name "*.log" -type f 2>/dev/null
find / -name "id_rsa" -type f 2>/dev/null
find / -name "*.key" -type f 2>/dev/null
find / -name "*.pem" -type f 2>/dev/null
find / -name ".env" -type f 2>/dev/null

# Recently modified files
find / -mmin -10 -type f 2>/dev/null

# Writable directories
find / -writable -type d 2>/dev/null
```

## Source

- Repository: `momenbasel/htb-writeups`
- Path: `resources/cheatsheets/linux-enumeration.md`
- Commit: `a3a1efa73e3a935bc423941ac622fde48475b6c6`
- URL: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/resources/cheatsheets/linux-enumeration.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
