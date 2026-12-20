# Mona

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86D72A0516DDA3AA`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Battlegrounds/Mona.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Mona.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF 11
**Difficulty:** 

## Description

Public ctf 11 write-up for Mona.

## Concept

Reproduce the documented solution for Mona and recover the flag.

## Objective

Reproduce the documented solution for Mona and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

nmap, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
Nmap scan report for {target_ip}
Host is up (0.25s latency).
Not shown: 65523 closed tcp ports (reset)
PORT      STATE SERVICE    VERSION
21/tcp    open  ftp        ProFTPD
| ftp-anon: Anonymous FTP login allowed (FTP code 230)
|_drwxr-xr-x  13 1001     root         4096 May 25  2020 TeamCity
22/tcp    open  ssh        OpenSSH 8.2p1 Ubuntu 4ubuntu0.1 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|   3072 b5:27:ac:f0:43:8a:ee:eb:ec:38:c2:2a:a5:f9:4d:c3 (RSA)
|   256 f8:14:15:ba:88:7c:97:e1:8e:35:b9:44:c2:bd:bb:9a (ECDSA)
|_  256 c3:4a:00:b5:c6:f8:52:22:8d:79:18:2c:f9:6d:b7:43 (ED25519)
111/tcp   open  rpcbind    2-4 (RPC #100000)
| rpcinfo:
|   program version    port/proto  service
|   100000  2,3,4        111/tcp   rpcbind
|   100000  2,3,4        111/udp   rpcbind
|   100000  3,4          111/tcp6  rpcbind
|   100000  3,4          111/udp6  rpcbind
|   100003  3           2049/udp   nfs
|   100003  3           2049/udp6  nfs
|   100003  3,4         2049/tcp   nfs
|   100003  3,4         2049/tcp6  nfs
|   100005  1,2,3      36871/udp   mountd
|   100005  1,2,3      39271/tcp   mountd
|   100005  1,2,3      46641/udp6  mountd
|   100005  1,2,3      60385/tcp6  mountd
|   100021  1,3,4      35996/udp6  nlockmgr
|   100021  1,3,4      36963/udp   nlockmgr
|   100021  1,3,4      37443/tcp   nlockmgr
|   100021  1,3,4      40711/tcp6  nlockmgr
|   100227  3           2049/tcp   nfs_acl
|   100227  3           2049/tcp6  nfs_acl
|   100227  3           2049/udp   nfs_acl
|_  100227  3           2049/udp6  nfs_acl
2049/tcp  open  nfs        3-4 (RPC #100003)
8111/tcp  open  http       Apache Tomcat (language: en)
| http-methods:
|_  Supported Methods: GET HEAD POST OPTIONS
|_http-favicon: Unknown favicon MD5: CEE18E28257988B40028043E65A6C2A3
| http-title: Log in to TeamCity &mdash; TeamCity
|_Requested resource was /login.html
9090/tcp  open  tcpwrapped
34171/tcp open  java-rmi   Java RMI
37443/tcp open  nlockmgr   1-4 (RPC #100021)
38975/tcp open  tcpwrapped
39271/tcp open  mountd     1-3 (RPC #100005)
45563/tcp open  mountd     1-3 (RPC #100005)
51621/tcp open  mountd     1-3 (RPC #100005)
Device type: general purpose
Running: Linux 4.X|5.X
OS CPE: cpe:/o:linux:linux_kernel:4 cpe:/o:linux:linux_kernel:5
OS details: Linux 4.15 - 5.19
Uptime guess: 26.475 days (since Fri Apr 11 04:56:20 2025)
Network Distance: 2 hops
TCP Sequence Prediction: Difficulty=262 (Good luck!)
IP ID Sequence Generation: All zeros
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

TRACEROUTE (using port 110/tcp)
HOP RTT       ADDRESS
1   252.45 ms {target_ip}
2   252.44 ms {target_ip}

NSE: Script Post-scanning.
Initiating NSE at 16:20
Completed NSE at 16:20, 0.00s elapsed
Initiating NSE at 16:20
Completed NSE at 16:20, 0.00s elapsed
Initiating NSE at 16:20
Completed NSE at 16:20, 0.00s elapsed
Read data files from: /usr/share/nmap
OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) sc
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ┌──(randark㉿kali)-[~]
└─$ ftp {target_ip}
Connected to {target_ip}.
220 ProFTPD Server (Debian) [::ffff:{target_ip}]
Name ({target_ip}:randark): anonymous
331 Anonymous login ok, send your complete email address as your password
Password: 
230 Anonymous access granted, restrictions apply
Remote system type is UNIX.
Using binary mode to transfer files.
ftp> ls -lah
229 Entering Extended Passive Mode (|||2776|)
150 Opening ASCII mode data connection for file list
drwxr-xr-x   3 root     root         4.0k May 25  2020 .
drwxr-xr-x   3 root     root         4.0k May 25  2020 ..
drwxr-xr-x  13 1001     root         4.0k May 25  2020 TeamCity
226 Transfer complete
ftp> cd TeamCity
250 CWD command successful
ftp> ls -lah
229 Entering Extended Passive Mode (|||53314|)
150 Opening ASCII mode data connection for file list
drwxr-xr-x  13 1001     root         4.0k May 25  2020 .
drwxr-xr-x   3 root     root         4.0k May 25  2020 ..
drwxr-xr-x   2 1001     1001         4.0k May 25  2020 bin
-rwxr-xr-x   1 1001     1001            0 May 16  2020 BUILD_78475
drwxr-xr-x  13 1001     1001         4.0k May  7 08:11 buildAgent
drwxr-xr-x   6 1001     1001         4.0k May  7 08:11 .Build

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Battlegrounds/Mona.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Mona.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
