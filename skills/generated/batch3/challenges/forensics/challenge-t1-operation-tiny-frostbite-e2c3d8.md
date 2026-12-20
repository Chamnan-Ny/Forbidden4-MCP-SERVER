---
id: challenge-t1-operation-tiny-frostbite-e2c3d8
name: T1: Operation Tiny Frostbite
description: The Zip file contains a pcap file. If we open it in Wireshark, and scroll through the packets, we find some HTTP packets. If we apply the filter http, we see that the attacker was searching subdomains, and found /admin/login.php. We also see a POST request to /register.php. If we take a look at the "HTML Form URL Encoded" part of that packet, we see the username frostyfox, and the password the attacker used.
category: forensics
triggers: [t1 operation tiny frostbite, network_forensics, tryhackme, operation, tiny, frostbite]
tools: [python, strings, file, wireshark]
artifacts: [.pcapng]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: gh05t-1337-ctf-writeups-6f0825223075
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# T1: Operation Tiny Frostbite

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `gh05t-1337-ctf-writeups-6f0825223075.json` (`TECH-ABC378DD831BAD87`)
**Source validation:** `imported`

## When to use

- T1: Operation Tiny Frostbite
- network_forensics
- TryHackMe

## Steps

### 1. Q3

This is the Question that probably took everyone the longest. To solve it, let's first take a look at the remaining HTTP requests. There are some more requests to /admin subpages, but they don't seem too interesting. What's more interesting, is the GET requests, that go from the server to the attacker. so, let's filter for http.request.method == "GET" && ip.dst == {target_ip}. If we right-click on the GET request to /exp_file_credentials, and click on Follow > TCP Stream, we see that the victim

```bash
python analyze.py -c ../bccc.pcapng -s SuP3RSeCrEt
```

**Expected:** we see that the victim was downloading an ELF file from the attacker.

### 2. Q4

After this, the last question is pretty straight forward. In the original pcap file, we can just filter for the magic number of zip files to find the zip: it yields a single TCP packet. If we right-click it's Data section, and click on Show Packet Bytes, we see the full zip. We can then select Show as Raw and click Save as... to save it as a zip, and extract that zip file using the password found in Q3. We can then take a look at the database (for example by just putting it in a text editor), an

**Expected:** tcp contains 50:4b:03:04

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
