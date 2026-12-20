---
id: challenge-walkthrough-fd69ab
name: Walkthrough (067ecc)
description: 1,Recon port scan 22/tcp sshOpenSSH 7.6p1 Ubuntu 4ubuntu0.3 80/tcp http Apache httpd 2.4.29 6379/tcp redis Redis key-value store 4.0.9 10000/tcp http MiniServ 1.910 (Webmin httpd) Check the services: When we check them, it would redirect to file console: But I can not find anything useful for us. port 10000 http: This service for us, we have known its version MiniServ 1.910 (Webmin httpd) We need to put this hostname into our hosts file. Then we get a login page: We don't have any credits, so let's come to check the version of the service and find something exploitable. Webmin 1.910 - 'Package
category: misc
triggers: [walkthrough, encoding, ctf 11]
tools: [burpsuite, netcat, python, strings, file, john, git]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-2e1ae8339ccb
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

**Source:** `jesusgavancho-ctf11-2e1ae8339ccb.json` (`TECH-61B256E2B215DDE7`)
**Source validation:** `imported`

## When to use

- Walkthrough
- encoding
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** There are only a few useful urls for us. /css /images /js /upload

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Redis is an open-source, in-memory data structure store, primarily used as a database, cache, and message broker. It supports various data structures such as strings, hashes, lists, sets, and sorted sets, among others. Redis is known for its high performance and supports operations like automatic persistence, replication, and clustering.

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: I can interact with Redis just using nc. I can run keys to list the current keys: nc {target_ip} 6379 keys * *0 This redis instance has nothing in it. I can add something: {target_ip}:6379> keys * (empty array) {target_ip}:6379> incr wither (integer) 1 {target_ip}:6379> keys * 1) "wither"

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Since I can write to redis, I basically have almost arbitrary write on the file system as the user redis is running as by writing the database to a file with the save command. The reason it’s “almost arbitrary” is because I can’t cleanly write a file, but rather, I can write my content with junk on either side. But there are many file-based attacks on Linux that are robust to the extra junk. For example, writing an SSH key. sshd will ignore the junk lines, and process lines that have a public ke

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: {target_ip}:6379> config get dir 1) "dir" 2) "/var/lib/redis"

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: {target_ip}:6379> config set dir ./.ssh OK {target_ip}:6379> config get dir 1) "dir" 2) "/var/lib/redis/.ssh"

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
