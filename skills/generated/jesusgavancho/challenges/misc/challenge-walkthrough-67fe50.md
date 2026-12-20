---
id: challenge-walkthrough-67fe50
name: Walkthrough (bd14b1)
description: 1,Recon So, /admin would be our target In the bottom of this page, we can find so many versions of services. Pi-hole Version v3.1.4 Web Interface Version v3.1 FTL Version v2.10 By searching them from google and we can find one RCE from exploit-db. Pi-hole < 4.4 - Authenticated Remote Code Execution But very sadly, we don't have any password to pass the auth. Knowing the target operating system and device, while keeping in mind how the Mirai botnet operates, it can be assumed that the default user credentials have been unchanged. A quicksearch reveals that the default Raspbian credentials are p
category: misc
triggers: [walkthrough, networking, ctf 11]
tools: [gobuster, strings, file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-5fb7593439b7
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

**Source:** `jesusgavancho-ctf11-5fb7593439b7.json` (`TECH-084E5ACC036F1F9C`)
**Source validation:** `imported`

## When to use

- Walkthrough
- networking
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 6.7p1 Debian 5+deb8u3 (protocol 2.0) | ssh-hostkey: | 1024 aa:ef:5c:e0:8e:86:97:82:47:ff:4a:e5:40:18:90:c5 (DSA) | 2048 e8:c1:9d:c5:43:ab:fe:61:23:3b:d7:e4:af:9b:74:18 (RSA) | 256 b6:a0:78:38:d0:c8:10:94:8b:44:b2:ea:a0:17:42:2b (ECDSA) |_ 256 4d:68:40:f7:20:c4:e5:52:80:7a:44:38:b8:a2:a7:52 (ED25519) 53/tcp open domain dnsmasq 2.76 | dns-nsid: |_ bind.version: dnsmasq-2.76 80/tcp open http lighttpd 1.4.35 |_http-title: Site doesn't have a title (

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
/admin                (Status: 301) [Size: 0]
/versions             (Status: 200) [Size: 18]
```

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: it is very lucky sudo -l Matching Defaults entries for pi on localhost: env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin User pi may run the following commands on localhost: (ALL : ALL) ALL (ALL) NOPASSWD: ALL Then we just need to sudo /bin/bash -p and then get the root shell. but the root.txt is lost, and it said I lost my original root.txt! I think I may have a backup on my USB stick... So we need to continue to enumerate this file system. I found another hint here `/media/usbstick/damnit.txt` Damnit! Sorry man I accidentally deleted your files off the USB stick. So we need to find a way to get the lost file back. While not the intended method, strings will immediately reveal the flag if run on /dev/sdb.

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
/dev/sdb 通常指的是系统中的第二块硬盘或存储设备。

在 Linux 系统中，所有存储设备（硬盘、USB 驱动器等）会在 /dev 目录下表示为设备文件。命名规则如下：

/dev/sda：表示系统中的第一块 SCSI/SATA 硬盘。
/dev/sdb：通常表示第二块 SCSI/SATA 硬盘。
/dev/sdc、/dev/sdd 等：依次表示第三、第四块硬盘。
```

## Placeholders to review

`SCSI`, `SATA`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
