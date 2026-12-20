---
id: challenge-sweettooth-inc-080262
name: Sweettooth Inc.
description: Sweettooth Inc. needs your help to find out how secure their system is!
category: crypto
triggers: [sweettooth inc., rsa, unknown, sweettooth, inc.]
tools: [nmap, curl, wget, socat, python, file, git, docker]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-94df4d792a63
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Sweettooth Inc.

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-94df4d792a63.json` (`TECH-F713080884615370`)
**Source validation:** `imported`

## When to use

- Sweettooth Inc.
- rsa
- Unknown

## Steps

### 1. Task 2 Enumeration

Do a TCP portscan. What is the name of the database software running on one of these ports? InfluxDB*

**Expected:** ┌──(witty㉿kali)-[~/Downloads/marshalsec/target] └─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn .----. .-. .-. .----..---. .----. .---. .--. .-. .-. | {} }| { } |{ {__ {_ _}{ {__ / ___} / {} \ | `| | | .-. \| {_} |.-._} } | | .-._} }\ }/ /\ \| |\ | `-' `-'`-----'`----' `-' `----' `---' `-' `-'`-' `-' The Modern Day Port Scanner. ________________________________________ : https://discord.gg/GFrQsGy : : https://github.com/RustScan/RustScan : -------------------------------------- Nmap

### 2. Task 3 Database exploration and user flag

What is the database user you find? o5yY6yya* What was the temperature of the water tank at 1621346400 (UTC Unix Timestamp)? 22.5* What is the highest rpm the motor of the mixer reached? 4875* What username do you find in one of the databases? uzJk6Ry98d8C* user.txt <REDACTED_FLAG>*

**Expected:** https://docs.influxdata.com/influxdb/v1.8/tools/shell/ ┌──(witty㉿kali)-[~/Downloads] └─$ influx -host {target_ip} -port 8086 Connected to http://{target_ip}:8086 version 1.3.0 InfluxDB shell version: 1.6.7~rc0 > help Usage: connect connects to another node specified by host:port auth prompts for username and password pretty toggles pretty print for the json format chunked turns on chunked responses from server chunk size sets the size of the chunked responses. Set to 0 to reset to the default ch

### 3. Task 4 Privilege escalation

/root/root.txt <REDACTED_FLAG>*

**Expected:** uzJk6Ry98d8C@ed2300f3fc23:~$ ip a 1: lo: mtu 65536 qdisc noqueue state UNKNOWN group default link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00 inet 127.0.0.1/8 scope host lo valid_lft forever preferred_lft forever 6: eth0: mtu 1500 qdisc noqueue state UP group default link/ether 02:42:ac:11:00:02 brd ff:ff:ff:ff:ff:ff inet {target_ip}/16 brd {target_ip} scope global eth0 valid_lft forever preferred_lft forever uzJk6Ry98d8C@ed2300f3fc23:~$ ls -lah /run/docker.sock srw-rw-rw- 1 root influxdb 0

### 4. Task 5 Escape!

The second /root/root.txt <REDACTED_FLAG>* Documented artifact: root@5debc1bdaeec:/root# cd /mnt root@5debc1bdaeec:/mnt# ls bin etc initrd.img.old lost+found opt run sys var boot home lib media proc sbin tmp vmlinuz dev initrd.img lib64 mnt root srv usr vmlinuz.old root@5debc1bdaeec:/mnt# cd root root@5debc1bdaeec:/mnt/root# ls root.txt root@5debc1bdaeec:/mnt/root# cat root.txt <REDACTED_FLAG> uzJk6Ry98d8C@ed2300f3fc23:/tmp$ cd /root -bash: cd: /root: Permission denied uzJk6Ry98d8C@ed2300f3fc23:/tmp$ exit logout

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
