---
id: challenge-blue-baby-shark-257415
name: Blue Baby Shark
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: forensics
triggers: [blue baby shark, network_forensics, vu cyberthon 2023, blue, baby, shark]
tools: [file, wireshark]
artifacts: [.pcapng]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-92762c2eef5c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Blue Baby Shark

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-92762c2eef5c.json` (`TECH-179C599F5A95C532`)
**Source validation:** `imported`

## When to use

- Blue Baby Shark
- network_forensics
- VU Cyberthon 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a packet capture file! Let's open it in WireShark: Let's look at the "Protocol Hierarchy" in "Statistics" tab: In here, we see there are 3 protocols: Dropbox LAN sync Discovery, TCP, ICMP. The Dropbox protocol looks very interesting, as sometimes bad actors will use Dropbox to host their C2 (Command and Control) infrastructure: Hmm... No idea what we can do with that at the moment. In the bottom of the packet capture, I saw that very sussy data. Le

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Network-Security/Blue-Baby-Shark)-[2023.02.25|15:54:42(HKT)]
└> file Blue\ Baby\ Shark.pcapng
Blue Baby Shark.pcapng: pcapng capture file - version 1.0
```

**Expected:** we see there are 3 protocols: Dropbox LAN sync Discovery, TCP, ICMP.

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's a packet capture file! Let's open it in WireShark: Let's look at the "Protocol Hierarchy" in "Statistics" tab: In here, we see there are 3 protocols: Dropbox LAN sync Discovery, TCP, ICMP. The Dropbox protocol looks very interesting, as sometimes bad actors will use Dropbox to host their C2 (Command and Control) infrastructure: Hmm... No idea what we can do with that at the moment. In the bottom of the packet capture, I saw that very sussy data. Le

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Network-Security/Blue-Baby-Shark)-[2023.02.25|15:55:32(HKT)]
└> wireshark Blue\ Baby\ Shark.pcapng
```

**Expected:** we see there are 3 protocols: Dropbox LAN sync Discovery, TCP, ICMP.

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
