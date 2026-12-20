---
id: challenge-knock-knock-ceb8eb
name: kNOCk kNOCk
description: 198 solves / 50 points Difficulty: Intro Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: forensics
triggers: [knock knock, network_forensics, pwnme 2023 8 bits, knock]
tools: [file, wireshark]
artifacts: [.pcapng, .xz]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-6a6aee56e66f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# kNOCk kNOCk

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-6a6aee56e66f.json` (`TECH-C57D8B3E6DAE48AD`)
**Source validation:** `imported`

## When to use

- kNOCk kNOCk
- network_forensics
- PwnMe 2023 8 Bits

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a pcap (Packet capture) file! Let's open it via WireShark: We can see that there are 15144 packets. In "Statistics" -> "Protocol Hierarchy", we can see different protocols has been captured in this pcap file: In TCP protocol, there are 6 HTTP packets, and the "Media Type" is interesting to us. We can export that object: As you can see, the MalPack.deb is a Debian package. Hmm... That looks very, very sussy! Let's view it's contents without extracti

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:46:34(HKT)]
└> file Intro.pcapng
Intro.pcapng: pcapng capture file - version 1.0
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:57:06(HKT)] └> dpkg -c MalPack.deb drwxrwxr-x remnux/remnux 0 2023-04-13 18:50 ./ drwxrwxr-x remnux/remnux 0 2023-04-13 18:50 ./usr/ drwxrwxr-x remnux/remnux 0 2023-04-13 18:50 ./usr/local/ drwxrwxr-x remnux/remnux 0 2023-04-13 21:16 ./usr/local/bin/ -rwxrwxr-x remnux/remnux 46 2023-04-13 21:16 ./usr/local/bin/simplescript.sh

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's a pcap (Packet capture) file! Let's open it via WireShark: We can see that there are 15144 packets. In "Statistics" -> "Protocol Hierarchy", we can see different protocols has been captured in this pcap file: In TCP protocol, there are 6 HTTP packets, and the "Media Type" is interesting to us. We can export that object: As you can see, the MalPack.deb is a Debian package. Hmm... That looks very, very sussy! Let's view it's contents without extracti

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:46:40(HKT)]
└> wireshark Intro.pcapng
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:57:06(HKT)] └> dpkg -c MalPack.deb drwxrwxr-x remnux/remnux 0 2023-04-13 18:50 ./ drwxrwxr-x remnux/remnux 0 2023-04-13 18:50 ./usr/ drwxrwxr-x remnux/remnux 0 2023-04-13 18:50 ./usr/local/ drwxrwxr-x remnux/remnux 0 2023-04-13 21:16 ./usr/local/bin/ -rwxrwxr-x remnux/remnux 46 2023-04-13 21:16 ./usr/local/bin/simplescript.sh

### 3. Find the flag (command 3)

In this challenge, we can download a file: It's a pcap (Packet capture) file! Let's open it via WireShark: We can see that there are 15144 packets. In "Statistics" -> "Protocol Hierarchy", we can see different protocols has been captured in this pcap file: In TCP protocol, there are 6 HTTP packets, and the "Media Type" is interesting to us. We can export that object: As you can see, the MalPack.deb is a Debian package. Hmm... That looks very, very sussy! Let's view it's contents without extracti

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:52:11(HKT)]
└> file MalPack.deb
MalPack.deb: Debian binary package (format 2.0), with control.tar.xz, data compression xz
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:57:06(HKT)] └> dpkg -c MalPack.deb drwxrwxr-x remnux/remnux 0 2023-04-13 18:50 ./ drwxrwxr-x remnux/remnux 0 2023-04-13 18:50 ./usr/ drwxrwxr-x remnux/remnux 0 2023-04-13 18:50 ./usr/local/ drwxrwxr-x remnux/remnux 0 2023-04-13 21:16 ./usr/local/bin/ -rwxrwxr-x remnux/remnux 46 2023-04-13 21:16 ./usr/local/bin/simplescript.sh

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
