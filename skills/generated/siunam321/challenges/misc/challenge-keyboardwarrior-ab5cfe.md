---
id: challenge-keyboardwarrior-ab5cfe
name: keyboardwarrior
description: Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆ I found a PCAP of some Bluetooth packets being sent on this guy's computer. He's sending some pretty weird stuff, you should take a look. Author: v0rtex Difficulty: Medium
category: misc
triggers: [keyboardwarrior, encoding, buckeyectf 2022]
tools: [file, wireshark, tshark]
artifacts: [.pcap, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-33cac2a31e35
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# keyboardwarrior

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-33cac2a31e35.json` (`TECH-FD7C6C2D6D2ED326`)
**Source validation:** `imported`

## When to use

- keyboardwarrior
- encoding
- BuckeyeCTF 2022

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a pcap file, let's open it in WireShark! In WireShark, we can see that there are lots of BlueTooth packets, and the Human Interface Device is interesting to me, as the challenge's description is talking about sending some pretty weird stuff. Let's filter that! After fumbling around, I found that the Human Interface Device packets are something weird, as it only has 1 hex value is different. Now, we can use tshark (Command line version of WireShark) Documented artifact: ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/keyboardwarrior] └─# tshark -r keyboardwarrior.pcap -Y "btatt.value" -T fields -e btatt.value > weird_value.txt

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Misc/keyboardwarrior] └─# file keyboardwarrior.pcap keyboardwarrior.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Bluetooth HCI H4 with pseudo-header, capture length 262144)

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
