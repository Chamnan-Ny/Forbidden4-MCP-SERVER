---
id: challenge-web-of-lies-292e8b
name: Web of Lies
description: We found more weird traffic. We're concerned he's connected to a web of underground criminals.
category: forensics
triggers: [web of lies, network_forensics, ritsec ctf 2023, web, lies]
tools: [file, wireshark]
artifacts: [.pcapng]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-524e4860d8fb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web of Lies

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-524e4860d8fb.json` (`TECH-DEB26346202214E0`)
**Source validation:** `imported`

## When to use

- Web of Lies
- network_forensics
- RITSEC CTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a packet capture file! We can open it via WireShark: In "Statistcs" -> "Protocol Hierarchy", we can view which protocol is being captured: As you can see, it has some HTTP packets. Let's "Follow HTTP Stream"! Hmm... "Flag's not here". In WireShark, we can export all the HTTP object via: Then cat all of them: Umm... All of them are not the real flag... After fumbling around, I still don't know what can I do with those packets...

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Web-of-Lies)-[2023.04.02|13:34:41(HKT)]
└> file weboflies.pcapng
weboflies.pcapng: pcapng capture file - version 1.0
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Web-of-Lies/http)-[2023.04.02|13:42:59(HKT)] └> cat * Flag Not Found [...] Flag's not here [...]

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's a packet capture file! We can open it via WireShark: In "Statistcs" -> "Protocol Hierarchy", we can view which protocol is being captured: As you can see, it has some HTTP packets. Let's "Follow HTTP Stream"! Hmm... "Flag's not here". In WireShark, we can export all the HTTP object via: Then cat all of them: Umm... All of them are not the real flag... After fumbling around, I still don't know what can I do with those packets...

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Web-of-Lies)-[2023.04.02|13:34:42(HKT)]
└> wireshark weboflies.pcapng
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Web-of-Lies/http)-[2023.04.02|13:42:59(HKT)] └> cat * Flag Not Found [...] Flag's not here [...]

## Placeholders to review

`RITSEC`, `HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
