# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8FC0C184BDECCBED`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Cap/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Cap/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1, Recon port scan 21/tcp ftp vsfrpd 3.0.3 22/tcp ssh OpenSSH 8.2p1 80/tcp http gunicorn page analysis There are 3 pages \capture \ip \netstat \ip would be ifconfig \netstat would be netstat but capture like a wireshark, and we have try it and redirect to /data/1 not from /data/0 This a tricky thing and we successfully get something interesting from that And also we can use this credit to ssh connect to the machine. When I come to find root shell, there is nothing could be used or exploited. So let's come to the service directory. This is a really useful capability because it allows this one action without giving full root. In fact, I’ve set this capability on python on my VM so I don’t have to run sudo every time I want to start a Python webserver. cap_seduid has some good uses on binaries, but on something like Python which can take arbitrary user input, it is dangerous. Then we can us

## Concept

1, Recon port scan 21/tcp ftp vsfrpd 3.0.3 22/tcp ssh OpenSSH 8.2p1 80/tcp http gunicorn page analysis There are 3 pages \capture \ip \netstat \ip would be ifconfig \netstat would be netstat but capture like a wireshark, and we have try it and redirect to /data/1 not from /data/0 This a tricky thing and we successfully get something interesting from that And also we can use this credit to ssh connect to the machine. When I come to find root shell, there is nothing could be used or exploited. So let's come to the service directory. This is a really useful capability because it allows this one action without giving full root. In fact, I’ve set this capability on python on my VM so I don’t have to run sudo every time I want to start a Python webserver. cap_seduid has some good uses on binaries, but on something like Python which can take arbitrary user input, it is dangerous. Then we can us

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, wireshark, tcpdump

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
path = os.path.join(app.root_path, "upload", str(pcapid) + ".pcap")
ip = request.remote_addr
command = f"""python3 -c 'import os; os.setuid(0); os.system("timeout 5 tcpdump -w {path} -i any host {ip}")'"""

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
-rw-r--r-- 1 nathan nathan 4293 May 25  2021 app.py

nathan@cap:/var/www/html$ ls -l /usr/bin/python3
lrwxrwxrwx 1 root root 9 Mar 13  2020 /usr/bin/python3 -> python3.8

nathan@cap:/var/www/html$ ls -l /usr/bin/python3.8
-rwxr-xr-x 1 root root 5486384 Jan 27  2021 /usr/bin/python3.8

nathan@cap:/var/www/html$ getcap /usr/bin/python3.8
/usr/bin/python3.8 = cap_setuid,cap_net_bind_service+eip

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** Bind a socket to Internet domain privileged ports (port
numbers less than 1024).

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
* Make arbitrary manipulations of process UIDs (setuid(2),
setreuid(2), setresuid(2), setfsuid(2));
* forge UID when passing socket credentials via UNIX
domain sockets;
* write a user ID mapping in a user namespace (see
user_namespaces(7)).

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Cap/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Cap/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
