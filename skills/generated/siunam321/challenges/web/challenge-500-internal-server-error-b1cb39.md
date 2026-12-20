---
id: challenge-500-internal-server-error-b1cb39
name: 500 Internal Server Error
description: Public tfc ctf 2024 write-up for 500 Internal Server Error.
category: web
triggers: [500 internal server error, command_injection, tfc ctf 2024, internal, server, error]
tools: [curl, wget, python, file, docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-dd17fde55161
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# 500 Internal Server Error

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-dd17fde55161.json` (`TECH-2D4047F89183D740`)
**Source validation:** `imported`

## When to use

- 500 Internal Server Error
- command_injection
- TFC CTF 2024

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

### 2. Documented command 2

Run the documented command 2 and inspect its output.

### 3. Documented command 3

Run the documented command 3 and inspect its output.

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: It worked! The normal `id` command returned `uid=1000(www) gid=1000(www) gr`, while with argument `-u` returned `1000`! Hmm... Now I wonder which binary we can leverage to exfiltrate the flag. To see all the binaries in `/usr/bin/`, we can spawn a remote shell inside the Docker container:

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** After finding which binary we can take advantage of, I found the `wget` binary:

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: Ah ha! We can **use `wget` to write a PHP webshell into a publicly accessible path**! > Note: There're many more different ways to achieve the same goal. But wait, where's the publicly accessible path, the webroot of this web application? In the Apache config file, we can see this:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
