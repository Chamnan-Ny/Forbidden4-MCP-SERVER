---
id: challenge-wireshark-packet-operations-66cd88
name: Wireshark Packet Operations
description: In this room, we will cover the fundamentals of packet analysis with Wireshark and investigate the event of interest at the packet-level. Note that this is the second room of the Wireshark room trio, and it is suggested to visit the first room (Wireshark: The Basics) to practice and refresh your Wireshark skills before starting this one. In the first room, we covered the basics of the Wireshark by focusing on how it operates and how to use it to investigate traffic captures. In this room, we will cover advanced features of the Wireshark by focusing on packet-level details with Wireshark statis
category: forensics
triggers: [wireshark packet operations, network_forensics, unknown, wireshark, packet, operations]
tools: [nmap, netcat, file, wireshark]
artifacts: [.pcapng, .gz]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-78652a7d9b61
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Wireshark Packet Operations

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-78652a7d9b61.json` (`TECH-8D01F3FFE8592AA9`)
**Source validation:** `imported`

## When to use

- Wireshark Packet Operations
- network_forensics
- Unknown

## Steps

### 1. Introduction

In this room, we will cover the fundamentals of packet analysis with Wireshark and investigate the event of interest at the packet-level. Note that this is the second room of the Wireshark room trio, and it is suggested to visit the first room (Wireshark: The Basics) to practice and refresh your Wireshark skills before starting this one. In the first room, we covered the basics of the Wireshark by focusing on how it operates and how to use it to investigate traffic captures. In this room, we wil Documented artifact: ┌──(kali㉿kali)-[~] └─$ nc -nvlp 4444 > Exercise.pcapng Ncat: Version 7.92 ( https://nmap.org/ncat ) Ncat: Listening on :::4444 Ncat: Listening on 0.0.0.0:4444 Ncat: Connection from {target_ip}. Ncat: Connection from {target_ip}:39626. ^C ┌──(kali㉿kali)-[~] └─$ ls -lah Exercise.pcapng -rw-r--r-- 1 kali kali 118M Oct 9 15:58 Exercise.pcapng nc {target_ip} 4444 < Exercise.pcapng

**Expected:** Show Split View button at the top right of this room page to show it.

### 2. Statistics | Summary

Statistics This menu provides multiple statistics options ready to investigate to help users see the big picture in terms of the scope of the traffic, available protocols, endpoints and conversations, and some protocol-specific details like DHCP, DNS and HTTP/2. For a security analyst, it is crucial to know how to utilise the statical information. This section provides a quick summary of the processed pcap, which will help analysts create a hypothesis for an investigation. You can use the "Stati Documented artifact: create an account in MaxMind then download country,city and asm(gzip) to use ┌──(kali㉿kali)-[~/Downloads] └─$ mv GeoLite2-Country_20221007.tar.gz ../wireshark_op ┌──(kali㉿kali)-[~/Downloads] └─$ cd ../wireshark_op ┌──(kali㉿kali)-[~/wireshark_op] └─$ ls Exercise.pcapng GeoLite2-ASN_20221007.tar.gz GeoLite2-Country_20221007.tar.gz GeoLite2-ASN_20221007 GeoLite2-City_20221007.tar.gz ┌──(kali㉿kali)-[~/wireshark_op] └─$ tar -xf GeoLite2-City_20221007.tar.gz ┌──(kali㉿kali)-[~/wir

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
