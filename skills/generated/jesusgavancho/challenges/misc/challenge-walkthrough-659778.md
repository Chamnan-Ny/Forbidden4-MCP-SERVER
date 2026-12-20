---
id: challenge-walkthrough-659778
name: Walkthrough (4de925)
description: 1,Recon That means friendzone.htb would not be the valid domain name administrator1.friendzone.red hr.friendzone.red uploads.friendzone.red seems like a target here. Email us at: info@friendzoneportal.red from the index page, So I think friendzoneportal.red would also be the valid domain. admin.friendzoneportal.red files.friendzoneportal.red imports.friendzoneportal.red vpn.friendzoneportal.red We can get these sub-domains Page check All of the friendzone.red sub-domains redirect to this page, so I would continue to enumerate its web-content. But I can found a login page from https://administr
category: misc
triggers: [walkthrough, encoding, ctf 11]
tools: [curl, netcat, python, file, smbclient, dig]
artifacts: [.jpg, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-0e8716e1b4b0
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

**Source:** `jesusgavancho-ctf11-0e8716e1b4b0.json` (`TECH-D43D6894F3F8437F`)
**Source validation:** `imported`

## When to use

- Walkthrough
- encoding
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 21/tcp open ftp vsftpd 3.0.3 22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 2048 a9:68:24:bc:97:1f:1e:54:a5:80:45:e7:4c:d9:aa:a0 (RSA) | 256 e5:44:01:46:ee:7a:bb:7c:e9:1a:cb:14:99:9e:2b:8e (ECDSA) |_ 256 00:4e:1a:4f:33:e8:a0:de:86:a6:e4:2a:5f:84:61:2b (ED25519) 53/tcp open domain ISC BIND 9.11.3-1ubuntu1.2 (Ubuntu Linux) | dns-nsid: |_ bind.version: 9.11.3-1ubuntu1.2-Ubuntu 80/tcp open http Apache httpd 2.4.29 ((Ubuntu)) |_http-ser

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: mbclient -L //{target_ip} Password for [WORKGROUP\wither]: Sharename Type Comment --------- ---- ------- print$ Disk Printer Drivers Files Disk FriendZone Samba Server Files /etc/Files general Disk FriendZone Samba Server Files Development Disk FriendZone Samba Server Files IPC$ IPC IPC Service (FriendZone server (Samba, Ubuntu)) Reconnecting with SMB1 for workgroup listing. Server Comment --------- ------- Workgroup Master --------- ------- WORKGROUP FRIENDZONE

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
cat creds.txt
creds for the admin THING:

admin:WORKWORKHhallelujah@#
```

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
dig axfr friendzone.htb @{target_ip}

; > DiG 9.20.2-1-Debian > axfr friendzone.htb @{target_ip}
;; global options: +cmd
; Transfer failed.
```

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** 443/tcp open ssl/http Apache httpd 2.4.29 |_http-title: 404 Not Found | ssl-cert: Subject: commonName=friendzone.red/organizationName=CODERED/stateOrProvinceName=CODERED/countryName=JO

### 6. Documented command 6

Run the documented command 6 and inspect its output.

```bash
dig axfr friendzone.red @{target_ip}

; > DiG 9.20.2-1-Debian > axfr friendzone.red @{target_ip}
;; global options: +cmd
friendzone.red.         604800  IN      SOA     localhost. root.localhost. 2 604800 86400 2419200 604800
friendzone.red.         604800  IN      AAAA    ::1
friendzone.red.         604800  IN      NS      localhost.
friendzone.red.         604800  IN      A       127.0.0.1
administrator1.friendzone.red. 604800 IN A      127.0.0.1
hr.friendzone.red.      604800  IN      A       127.0.0.1
uploads.friendzone.red. 604800  IN      A       127.0.0.1
friendzone.red.         604800  IN      SOA     localhost. root.localhost. 2 604800 86400 2419200 604800
;; Query time: 35 msec
;; SERVER: {target_ip}#53({target_ip}) (TCP)
;; WHEN: Tue Dec 10 05:28:03 EST 2024
;; XFR size: 8 records (messages 1, bytes 289)
```

## Placeholders to review

`THING`, `SOA`, `AAAA`, `SERVER`, `WHEN`, `EST`, `XFR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
