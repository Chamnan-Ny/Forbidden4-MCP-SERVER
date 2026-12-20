---
id: challenge-kioptrix-1-15a42a
name: Kioptrix: 1
description: I had tried this one before, but had failed to get it to work. Not even able to get it to run. Not sure entirely what I fixed to get it running this time, but I'll document the steps in case they're helpful. I use virtualbox on Windows 10. I tend to do vulnhub VMs by running the VM in one instance and Kali next to it in another. My windows PC is a beast, and so I have no issue running these VMs performance or space wise. 1. Kioptrix: 1 is a VMWare VM. It comes down in a .rar, which I extracted, revealing a VMDK file. 2. I create a new VM in virtual box (normally I import the .ova, not possible
category: web
triggers: [kioptrix 1, general, unknown, kioptrix]
tools: [nmap, dirb, file, openssl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-e0e5caa5a0ae
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Kioptrix: 1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-e0e5caa5a0ae.json` (`TECH-DACC4937D6BA1267`)
**Source validation:** `imported`

## When to use

- Kioptrix: 1
- general
- Unknown

## Steps

### 1. Recon

Nmap -p- reveals: A full scan (-T4 -A) revealed: A dirb on the website at 80 reveals: This reveals three things installed on the apache website: Module mod_perl (whose index page also suggests this is Apache 1.3b5) (under manual/mod) Multi Router Traffic Grapher (MRTG 2.9.6) (under /mrtg) Webalizer Version 2.01 (under /usage) Documented artifact: ---- Scanning URL: http://{target_ip}/ ---- + http://{target_ip}/~operator (CODE:403|SIZE:273) + http://{target_ip}/~root (CODE:403|SIZE:269) + http://{target_ip}/cgi-bin/ (CODE:403|SIZE:272) + http://{target_ip}/index.html (CODE:200|SIZE:2890) ==> DIRECTORY: http://{target_ip}/manual/ ==> DIRECTORY: http://{target_ip}/mrtg/ ==> DIRECTORY: http://{target_ip}/usage/

**Expected:** PORT STATE SERVICE 22/tcp open ssh 80/tcp open http 111/tcp open rpcbind 139/tcp open netbios-ssn 443/tcp open https 32768/tcp open filenet-tms ... PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 2.9p2 (protocol 1.99) | ssh-hostkey: | 1024 b8:74:6c:db:fd:8b:e6:66:e9:2a:2b:df:5e:6f:64:86 (RSA1) | 1024 8f:8e:5b:81:ed:21:ab:c1:80:e1:57:a3:3c:85:c4:71 (DSA) |_ 1024 ed:4e:a9:4a:06:14:ff:15:14:ce:da:3a:80:db:e2:81 (RSA) |_sshv1: Server supports SSHv1 80/tcp open http Apache httpd 1.3.20 ((Unix) (Re

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
