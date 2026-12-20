---
id: challenge-port-forwarding-with-socat-ce036b
name: port forwarding with socat
description: Run the following command in local machine. With command above, we can access to http://localhost:8080/ and get the content of the remote website.
category: pwn
triggers: [port forwarding with socat, general, unknown, port, forwarding, socat]
tools: [netcat, socat]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-d1c5f4be10d3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# port forwarding with socat

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-d1c5f4be10d3.json` (`TECH-803F55C48BC1389F`)
**Source validation:** `imported`

## When to use

- port forwarding with socat
- general
- Unknown

## Steps

### 1. Port Forwarding

Run the following command in local machine. With command above, we can access to http://localhost:8080/ and get the content of the remote website.

```bash
socat tcp-listen:8080,fork tcp::80
```

### 2. Port Forwarding (from Remote Machine)

Run the following command in remote machine. With command above, we can access to http://:1234 in local machine, and get the content of the remote 8080 port.

```bash
socat tcp-listen:1234,fork,reuseaddr tcp:localhost:8080
```

### 3. 2. Make a Connection between Local Port and Remote Port

In remote machine,

```bash
socat tcp:: tcp::,fork &
```

### 4. 3. Confirmation in Your Local Machine

You can connect the remote shell, confirm by some commands.

```bash
whoami
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
