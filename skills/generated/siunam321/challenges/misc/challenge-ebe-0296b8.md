---
id: challenge-ebe-0296b8
name: EBE
description: Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆ 426 solves / 183 points
category: misc
triggers: [ebe, general, la ctf 2023]
tools: [file, wireshark, tshark]
artifacts: [.pcap]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-3322c69446bc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# EBE

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-3322c69446bc.json` (`TECH-C8F81217AE0C69AD`)
**Source validation:** `imported`

## When to use

- EBE
- general
- LA CTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a Packet Capture file! Let's open it via WireShark: As you can see, it's full of UDP traffics. In the challenge's description, those UDP traffics are abided by RFC 3514. The evil bit is a fictional IPv4 packet header field proposed in RFC 3514, a humorous April Fools' Day RFC from 2003 authored by Steve Bellovin. If you look at the "Data" field, you'll see a 1 byte data: However, if you take a look at the RFC 3514: Armed with above information, If

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Misc/EBE)-[2023.02.11|20:20:55(HKT)]
└> file EBE.pcap
EBE.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Ethernet, capture length 65535)
```

**Expected:** [...] 2. Syntax The high-order bit of the IP fragment offset field is the only unused bit in the IP header. Accordingly, the selection of the bit position is not left to IANA. Bellovin Informational [Page 1] RFC 3514 The Security Flag in the IPv4 Header 1 April 2003 The bit field is laid out as follows: 0 +-+ |E| +-+ Currently-assigned values are defined as follows: 0x0 If the bit is set to 0, the packet has no evil intent. Hosts, network elements, etc., SHOULD assume that the packet is harmless

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's a Packet Capture file! Let's open it via WireShark: As you can see, it's full of UDP traffics. In the challenge's description, those UDP traffics are abided by RFC 3514. The evil bit is a fictional IPv4 packet header field proposed in RFC 3514, a humorous April Fools' Day RFC from 2003 authored by Steve Bellovin. If you look at the "Data" field, you'll see a 1 byte data: However, if you take a look at the RFC 3514: Armed with above information, If

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Misc/EBE)-[2023.02.11|20:20:57(HKT)]
└> wireshark EBE.pcap
```

**Expected:** [...] 2. Syntax The high-order bit of the IP fragment offset field is the only unused bit in the IP header. Accordingly, the selection of the bit position is not left to IANA. Bellovin Informational [Page 1] RFC 3514 The Security Flag in the IPv4 Header 1 April 2003 The bit field is laid out as follows: 0 +-+ |E| +-+ Currently-assigned values are defined as follows: 0x0 If the bit is set to 0, the packet has no evil intent. Hosts, network elements, etc., SHOULD assume that the packet is harmless

### 3. Find the flag (command 3)

In this challenge, we can download a file: It's a Packet Capture file! Let's open it via WireShark: As you can see, it's full of UDP traffics. In the challenge's description, those UDP traffics are abided by RFC 3514. The evil bit is a fictional IPv4 packet header field proposed in RFC 3514, a humorous April Fools' Day RFC from 2003 authored by Steve Bellovin. If you look at the "Data" field, you'll see a 1 byte data: However, if you take a look at the RFC 3514: Armed with above information, If

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Misc/EBE)-[2023.02.11|20:53:46(HKT)]
└> tshark -r EBE.pcap -Y "ip.flags.rb == 0x0" -T fields -e data | xxd -r -p
<REDACTED_FLAG>
```

**Expected:** [...] 2. Syntax The high-order bit of the IP fragment offset field is the only unused bit in the IP header. Accordingly, the selection of the bit position is not left to IANA. Bellovin Informational [Page 1] RFC 3514 The Security Flag in the IPv4 Header 1 April 2003 The bit field is laid out as follows: 0 +-+ |E| +-+ Currently-assigned values are defined as follows: 0x0 If the bit is set to 0, the packet has no evil intent. Hosts, network elements, etc., SHOULD assume that the packet is harmless

## Placeholders to review

`EBE`, `HKT`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
