---
id: challenge-walkthrough-8192fd
name: Walkthrough (9243fd)
description: 1, Recon From port 80, we could not find anything useful. We can use HexChat or irssi to check what is going on here. We get the version of Unreal {target_ip} By searching that exploits ,we found UnrealIRCd {target_ip} Backdoor https://github.com/Ranger11Danger/UnrealIRCd-{target_ip}-Backdoor.git Just change the script and run it, then we can get the shell as ircd 2, shell as djmardov when I come to /home/djmardov, I want to check the user.txt, but we did not have the permission to open it. When I see the steg , I would use the tool steghide. And I only have the image of index page to crack, s
category: misc
triggers: [walkthrough, encoding, ctf 11]
tools: [file, steghide, git]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-e8796a033322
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

**Source:** `jesusgavancho-ctf11-e8796a033322.json` (`TECH-44116836A81016ED`)
**Source validation:** `imported`

## When to use

- Walkthrough
- encoding
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 6.7p1 Debian 5+deb8u4 (protocol 2.0) | ssh-hostkey: | 1024 6a:5d:f5:bd:cf:83:78:b6:75:31:9b:dc:79:c5:fd:ad (DSA) | 2048 75:2e:66:bf:b9:3c:cc:f7:7e:84:8a:8b:f0:81:02:33 (RSA) | 256 c8:a3:a2:5e:34:9a:c4:9b:90:53:f7:50:bf:ea:25:3b (ECDSA) |_ 256 8d:1b:43:c7:d0:1a:4c:05:cf:82:ed:c1:01:63:a2:0c (ED25519) 80/tcp open http Apache httpd 2.4.10 ((Debian)) |_http-server-header: Apache/2.4.10 (Debian) |_http-title: Site doesn't have a title (text/html). 11

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** IRC IRC（英语：Internet Relay Chat，直译：因特网中继聊天）是一种应用层的协议。其主要用于群体聊天，但同样也可以用于个人对个人的聊天。IRC使用的服务器端口有6667（明文传输，如irc://irc.libera.chat）、6697（SSL加密传输，如ircs://irc.libera.chat:6697）等。

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: Your host is irked.htb, running version Unreal3.2.8.1 02:42 -!- This server was created Mon May 14 2018 at 13:12:50 EDT 02:42 -!- irked.htb Unreal3.2.8.1 iowghraAsORTVSxNCWqBzvdHtGp lvhopsmntikrRcaqOALQbSeIKVfMCuzNTGj

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Super elite steg backup pw UPupDOWNdownLRlrBAbaSSss

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** extract - I want to extract data -sf irked.jpg - give the file to extract from -p - passphrase

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: djmardov@irked:/dev/shm$ viewuser This application is being devleoped to set and test user permissions It is still being actively developed (unknown) :0 2019-04-03 06:34 (:0) djmardov pts/2 2019-04-04 09:01 ({target_ip}) sh: 1: /tmp/listusers: not found

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
