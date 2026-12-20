---
id: challenge-sunset-1-2bf9c3
name: Sunset 1
description: Unlike fun with flags, the sunset vms used normal network-assigned ips, so I needed to find where it was first. A bit tricky, since I run a lot of things on my home network, and the machine didn't leap out at me. I got the ips and then started nmapping them to find the target. Ultimately the machine netdiscover identified as PCS Systemtechnik GmbH was the correct one. A nmap -p- identified only 21 and 22 open, with an intense scan revealing:
category: crypto
triggers: [sunset 1, rsa, unknown, sunset]
tools: [nmap, file, john]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: chrispritchard-ctf-writeups-333ed02724c4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Sunset 1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-333ed02724c4.json` (`TECH-CC36BF18C8F3C758`)
**Source validation:** `imported`

## When to use

- Sunset 1
- rsa
- Unknown

## Steps

### 1. netdiscover to find the vm, nmap

Unlike fun with flags, the sunset vms used normal network-assigned ips, so I needed to find where it was first. A bit tricky, since I run a lot of things on my home network, and the machine didn't leap out at me. I got the ips and then started nmapping them to find the target. Ultimately the machine netdiscover identified as PCS Systemtechnik GmbH was the correct one. A nmap -p- identified only 21 and 22 open, with an intense scan revealing:

**Expected:** PORT STATE SERVICE VERSION 21/tcp open ftp pyftpdlib 1.5.5 | ftp-anon: Anonymous FTP login allowed (FTP code 230) |_-rw-r--r-- 1 root root 1062 Jul 29 2019 backup | ftp-syst: | STAT: | FTP server status: | Connected to: {target_ip}:21 | Waiting for username. | TYPE: ASCII; STRUcture: File; MODE: Stream | Data connection closed. |_End of status. 22/tcp open ssh OpenSSH 7.9p1 Debian 10 (protocol 2.0) | ssh-hostkey: | 2048 71:bd:fa:c5:8c:88:7c:22:14:c4:20:03:32:36:05:d6 (RSA) | 256 35:92:8e:16:43:0

### 2. Anonymous FTP backup

Connecting to the FTP endpoint, I found a file backup. Its contents look like the contents of a shadow file: Documented artifact: CREDENTIALS: office:$6$$9ZYTy.VI0M7cG9tVcPl.QZZi2XHOUZ9hLsiCr/avWTajSPHqws7.75I9ZjP4HwLN3Gvio5To4gjBdeDGzhq.X. datacenter:$6$$3QW/J4OlV3naFDbhuksxRXLrkR6iKo4gh.Zx1RfZC2OINKMiJ/6Ffyl33OFtBvCI7S4N1b8vlDylF2hG2N0NN/ sky:$6$$Ny8IwgIPYq5pHGZqyIXmoVRRmWydH7u2JbaTo.H2kNG7hFtR.pZb94.HjeTK1MLyBxw8PUeyzJszcwfH0qepG0 sunset:$6$406THujdibTNu./R$NzquK0QRsbAUUSrHcpR2QrrlU3fA/SJo7sPDPbP3xcCR/lpbgMXS67Y27KtgLZAcJq9KZpEKEqBHFLzFSZ9bo/ space:$6$$4NccGQWPfiyfGKHgyhJBgiadOlP/FM4.Qwl1yIWP28ABx.YuOsiRaiKKU.4A1HKs9XLXtq8qFuC3W6SCE4Ltx/

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
