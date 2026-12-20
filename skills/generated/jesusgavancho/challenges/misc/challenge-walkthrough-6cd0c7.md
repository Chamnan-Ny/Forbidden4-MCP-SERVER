---
id: challenge-walkthrough-6cd0c7
name: Walkthrough (26740e)
description: 1,Recon Page check Then I would check all the web-contents Because of the index page have something interesting We are proud to announce our first client: Sparklays (Sparklays.com still under construction) So I guess there would be /sparklays, Then I get the code 403 forbidden. http://{target_ip}/sparklays/login.php There is nothing here, only the access denied here. http://{target_ip}/sparklays/admin.php But there seems like no POST request here.So there would nothing get back here. http://{target_ip}/sparklays/design/ There still a 403 code Forbidden here Then we can get into http://{target_
category: misc
triggers: [walkthrough, encoding, ctf 11]
tools: [nmap, gobuster, burpsuite, curl, wget, netcat, file]
artifacts: [.so, .jpg]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-65826e14c94d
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

**Source:** `jesusgavancho-ctf11-65826e14c94d.json` (`TECH-13FBF01AAEDD9031`)
**Source validation:** `imported`

## When to use

- Walkthrough
- encoding
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 7.2p2 Ubuntu 4ubuntu2.4 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 2048 a6:9d:0f:7d:73:75:bb:a8:94:0a:b7:e3:fe:1f:24:f4 (RSA) | 256 2c:7c:34:eb:3a:eb:04:03:ac:48:28:54:09:74:3d:27 (ECDSA) |_ 256 98:42:5f:ad:87:22:92:6d:72:e6:66:6c:82:c1:09:83 (ED25519) 80/tcp open http Apache httpd 2.4.18 ((Ubuntu)) |_http-server-header: Apache/2.4.18 (Ubuntu) |_http-title: Site doesn't have a title (text/html; charset=UTF-8). Service Info: OS: Linux; CPE: cp

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** root@kali# gobuster -u http://{target_ip} -w /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt -t 50 -x php ===================================================== Gobuster v2.0.0 OJ Reeves (@TheColonial) ===================================================== [+] Mode : dir [+] Url/Domain : http://{target_ip}/ [+] Threads : 100 [+] Wordlist : /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt [+] Status codes : 200,204,301,302,307,403 [+] Extensions : txt,html,php [+] Timeout : 1

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** root@kali# gobuster -u http://{target_ip}/sparklays -w /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt -x php ===================================================== Gobuster v2.0.1 OJ Reeves (@TheColonial) ===================================================== [+] Mode : dir [+] Url/Domain : http://{target_ip}/sparklays/ [+] Threads : 100 [+] Wordlist : /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt [+] Status codes : 200,204,301,302,307,403 [+] Extensions : php [+] Timeou

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** root@kali# gobuster -u http://{target_ip}/sparklays/design -w /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt -x php,html -t 20 ===================================================== Gobuster v2.0.1 OJ Reeves (@TheColonial) ===================================================== [+] Mode : dir [+] Url/Domain : http://{target_ip}/sparklays/design/ [+] Threads : 20 [+] Wordlist : /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt [+] Status codes : 200,204,301,302,307,403 [+] Ext

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: ens192 Link encap:Ethernet HWaddr 00:50:56:b9:87:2f inet addr:{target_ip} Bcast:{target_ip} Mask:{target_ip} inet6 addr: fe80::250:56ff:feb9:872f/64 Scope:Link inet6 addr: dead:beef::250:56ff:feb9:872f/64 Scope:Global UP BROADCAST RUNNING MULTICAST MTU:1500 Metric:1 RX packets:360406 errors:0 dropped:0 overruns:0 frame:0 TX packets:356115 errors:0 dropped:0 overruns:0 carrier:0 collisions:0 txqueuelen:1000 RX bytes:58641123 (58.6 MB) TX bytes:171116484 (171.1 MB) lo Link encap:Local Loopback inet addr:127.0.0.1 Mask:{target_ip} inet6 addr: ::1/128 Scope:Host UP LOOPBACK RUNNING MTU:65536 Metric:1 RX packets:34632 errors:0 dropped:0 overruns:0 frame:0 TX packets:34632 errors:0 dropped:0 overruns:0 carrier:0 collisions:0 txqueuelen:1000 RX bytes:2587256 (2.5 MB) TX bytes:2587256 (2.5 MB) virbr0 Link encap:Ethernet HWaddr fe:54:00:17:ab:49 inet addr:{target_ip} Bcast:{target_ip} Mask:{target_ip} UP BROADCAST RUNNING

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: time for i in $(seq 1 254); do (ping -c 1 192.168.122.${i} | grep "bytes from" &); done 64 bytes from {target_ip}: icmp_seq=1 ttl=64 time=0.036 ms 64 bytes from {target_ip}: icmp_seq=1 ttl=64 time=0.861 ms 64 bytes from {target_ip}: icmp_seq=1 ttl=64 time=1.05 ms

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
