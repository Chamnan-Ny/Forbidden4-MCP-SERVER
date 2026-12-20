# Cap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-285D17748BCA64F6`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/unclasified/Cap/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/Cap/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** easy

## Description

尝试直接访问 注意到右侧导航栏有以下功能点 Dashboard Security Snapshot (5 Second PCAP + Analysis) IP Config Network Status wappalyzer 检测到的技术指纹如下 在 Security Snapshot (5 Second PCAP + Analysis) 页面中，发现其链接为 http://{target_ip}/data/2 尝试将url中的参数换为0之后，得到一个pcap文件，在其中发现FTP登录凭据

## Concept

尝试直接访问 注意到右侧导航栏有以下功能点 Dashboard Security Snapshot (5 Second PCAP + Analysis) IP Config Network Status wappalyzer 检测到的技术指纹如下 在 Security Snapshot (5 Second PCAP + Analysis) 页面中，发现其链接为 http://{target_ip}/data/2 尝试将url中的参数换为0之后，得到一个pcap文件，在其中发现FTP登录凭据

## Objective

Reproduce the documented solution for Cap and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 资产探测
- Port 80 Web Service
- Port 21 FTP
- FLAG - USER

## Tools

nmap, python

## Phases

### analysis: 资产探测

尝试进行目录爆破 显然没有有价值信息

**Expected:** ┌──(randark ㉿ kali)-[~]
└─$ sudo ./tools/fscan-1.8.4/fscan -h {target_ip}
......
start infoscan
{target_ip}:21 open
{target_ip}:22 open
{target_ip}:80 open
[*] alive ports len is: 3
start vulscan
[*] WebTitle http://{target_ip}       code:200 len:19386  title:Security Dashboard

┌──(randark ㉿ kali)-[~]
└─$ sudo nmap -vv --min-rate=2000 -A -p- {target_ip}
......
Nmap scan report for bogon ({target_ip})
Host is up, received echo-reply ttl 63 (0.15s latency).
Scanned at 2025-03-19 20:24:24 CST for 72s
Not shown: 65532 closed tcp ports (reset)
PORT   STATE SERVICE REASON         VERSION
21/tcp open  ftp     syn-ack ttl 63 vsftpd 3.0.3
22/tcp open  ssh     syn-ack ttl 63 OpenSSH 8.2p1 Ubuntu 4ubuntu0.2 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|   3072 fa:80:a9:b2:ca:3b:88:69:a4:28:9e:39:0d:27:d5:75 (RSA)
| ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQC2vrva1a+HtV5SnbxxtZSs+D8/EXPL2wiqOUG2ngq9zaPlF6cuLX3P2QYvGfh5bcAIVjIqNUmmc1eSHVxtbmNEQjyJdjZOP4i2IfX/RZUA18dWTfEWlNaoVDGBsc8zunvFk3nkyaynn
...
┌──(randark ㉿ kali)-[~]
└─$ dirsearch -u {target_ip}
[20:24:45] Starting:
[20:25:54] 302 -  208B  - /data  ->  http://{target_ip}/
[20:25:54] 302 -  208B  - /data/adminer.php  ->  http://10.10.

### analysis: Port 80 Web Service

尝试直接访问 注意到右侧导航栏有以下功能点 Dashboard Security Snapshot (5 Second PCAP + Analysis) IP Config Network Status wappalyzer 检测到的技术指纹如下 在 Security Snapshot (5 Second PCAP + Analysis) 页面中，发现其链接为 http://{target_ip}/data/2 尝试将url中的参数换为0之后，得到一个pcap文件，在其中发现FTP登录凭据

Documented artifact:
nathan:Buck3tH4TF0RM3!

### analysis: Port 21 FTP

尝试使用获得的凭据进行登录

**Expected:** ┌──(randark㉿kali)-[~]
└─$ ftp nathan@{target_ip}
Connected to {target_ip}.
220 (vsFTPd 3.0.3)
331 Please specify the password.
Password: 
230 Login successful.
Remote system type is UNIX.
Using binary mode to transfer files.
ftp> ls -lah
229 Entering Extended Passive Mode (|||57378|)
150 Here comes the directory listing.
drwxr-xr-x    3 1001     1001         4096 May 27  2021 .
drwxr-xr-x    3 0        0            4096 May 23  2021 ..
lrwxrwxrwx    1 0        0               9 May 15  2021 .bash_history -> /dev/null
-rw-r--r--    1 1001     1001          220 Feb 25  2020 .bash_logout
-rw-r--r--    1 1001     1001         3771 Feb 25  2020 .bashrc
drwx------    2 1001     1001         4096 May 23  2021 .cache
-rw-r--r--    1 1001     1001          807 Feb 25  2020 .profile
lrwxrwxrwx    1 0        0               9 May 27  2021 .viminfo -> /dev/null
-r--------    1 1001     1001           33 Mar 19 12:23 user.txt
226 Directory send OK.

### flag_recovery: FLAG - USER

928f862234737ca80c7ef76a8bdeb8cd └─$ ssh nathan@{target_ip} ...... nathan@cap:~$ whoami nathan ╚ https://book.hacktricks.xyz/linux-hardening/privilege-escalation#open-shell-sessions tmux 3.0a /tmp/tmux-1001 Files with capabilities (limited to 50): /usr/bin/python3.8 = cap_setuid,cap_net_bind_service+eip /usr/bin/ping = cap_net_raw+ep /usr/bin/traceroute6.iputils = cap_net_raw+ep /usr/bin/mtr-packet = cap_net_raw+ep /usr/lib/x86_64-linux-gnu/gstreamer1.0/gstreamer-1.0/gst-ptp-helper = cap_net_bi

**Expected:** ## Port 22 SSH 脆弱凭据

使用FTP的凭据也可以登录SSH
...
## 提权至root

上传`linpeass.sh`自动化探测
...
可以看到`/usr/bin/python3.8`拥有极度敏感的能力`cap_setuid`

尝试加以利用
...
成功提权至root用户

## FLAG - ROOT

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/unclasified/Cap/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/Cap/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
