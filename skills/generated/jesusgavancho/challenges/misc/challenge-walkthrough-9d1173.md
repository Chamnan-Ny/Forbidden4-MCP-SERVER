---
id: challenge-walkthrough-9d1173
name: Walkthrough (04c645)
description: 1, enumerate the ports and services 22/tcp ssh 80/tcp http 2,check the web pages and enumerate the web contents /log_submit.php : In this page, we can get some information : there is no database and the output was on the screen. So let's try some SSTI vulners. Then we can get an important hint: [ ] Disable 'test' account Disable nopass That means there would be a test account and no-password!!!! So let's try to find them! But we did not find ant portal, so we guess would be a sub-domain as a portal. unlucky, it would be a rabbit hole. This is a message in XML format So let's try some XXE File 
category: misc
triggers: [walkthrough, encoding, ctf 11]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-62061d012bf4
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

**Source:** `jesusgavancho-ctf11-62061d012bf4.json` (`TECH-DD157EF72C3A1F25`)
**Source validation:** `imported`

## When to use

- Walkthrough
- encoding
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** resources [Status: 301, Size: 316, Words: 20, Lines: 10, Duration: 18ms]

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Tasks: [ ] Disable 'test' account on portal and switch to hashed password. Disable nopass. [X] Write tracker submit script [ ] Connect tracker submit script to the database [X] Fix developer group permissions

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: data=PD94bWwgIHZlcnNpb249IjEuMCIgZW5jb2Rpbmc9IklTTy04ODU5LTEiPz4KCQk8YnVncmVwb3J0PgoJCTx0aXRsZT4xMTwvdGl0bGU%2BCgkJPGN3ZT4xMTwvY3dlPgoJCTxjdnNzPjExPC9jdnNzPgoJCTxyZXdhcmQ%2BMTE8L3Jld2FyZD4KCQk8L2J1Z3JlcG9ydD4%3D url decode base64 decode 11 11 11 11

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: ]> &xxe;

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: ]> &xxe; CWE 9.8 1,000,000 We need to base64 encode and then url encode.

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: sshd:x:111:65534::/run/sshd:/usr/sbin/nologin systemd-coredump:x:999:999:systemd Core Dumper:/:/usr/sbin/nologin development:x:1000:1000:Development:/home/development:/bin/bash lxd:x:998:100::/var/snap/lxd/common/lxd:/bin/false usbmux:x:112:46:usbmux daemon,,,:/var/lib/usbmux:/usr/sbin/nologin

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
