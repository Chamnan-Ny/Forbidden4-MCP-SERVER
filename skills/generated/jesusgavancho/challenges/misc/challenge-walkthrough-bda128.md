---
id: challenge-walkthrough-bda128
name: Walkthrough (8d60f2)
description: 1, Recon port scan 21/tcp ftp vsfrpd 3.0.3 22/tcp ssh OpenSSH 8.2p1 80/tcp http gunicorn page analysis There are 3 pages \capture \ip \netstat \ip would be ifconfig \netstat would be netstat but capture like a wireshark, and we have try it and redirect to /data/1 not from /data/0 This a tricky thing and we successfully get something interesting from that And also we can use this credit to ssh connect to the machine. When I come to find root shell, there is nothing could be used or exploited. So let's come to the service directory. This is a really useful capability because it allows this one a
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [python, wireshark, tcpdump]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-d082f3d25328
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-d082f3d25328.json` (`TECH-8FC0C184BDECCBED`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: path = os.path.join(app.root_path, "upload", str(pcapid) + ".pcap") ip = request.remote_addr command = f"""python3 -c 'import os; os.setuid(0); os.system("timeout 5 tcpdump -w {path} -i any host {ip}")'"""

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: -rw-r--r-- 1 nathan nathan 4293 May 25 2021 app.py nathan@cap:/var/www/html$ ls -l /usr/bin/python3 lrwxrwxrwx 1 root root 9 Mar 13 2020 /usr/bin/python3 -> python3.8 nathan@cap:/var/www/html$ ls -l /usr/bin/python3.8 -rwxr-xr-x 1 root root 5486384 Jan 27 2021 /usr/bin/python3.8 nathan@cap:/var/www/html$ getcap /usr/bin/python3.8 /usr/bin/python3.8 = cap_setuid,cap_net_bind_service+eip

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** Bind a socket to Internet domain privileged ports (port numbers less than 1024).

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: * Make arbitrary manipulations of process UIDs (setuid(2), setreuid(2), setresuid(2), setfsuid(2)); * forge UID when passing socket credentials via UNIX domain sockets; * write a user ID mapping in a user namespace (see user_namespaces(7)).

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
