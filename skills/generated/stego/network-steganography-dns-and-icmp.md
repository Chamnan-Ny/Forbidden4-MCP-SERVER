---
id: network-steganography-dns-and-icmp
name: Network steganography — DNS and ICMP
description: Hidden data in DNS labels/TXT, ICMP payloads, TCP options, and packet timing.
category: stego
triggers: [dns stego, icmp stego, pcap, network, steganography, dns, icmp]
tools: [tshark, Wireshark]
artifacts: [.pcap]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-network-steganography-dns-and-icmp
source_type: technique
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [Scapy]
---
# Network steganography — DNS and ICMP

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-network-steganography-dns-and-icmp.json` (`TECH-2D07E3DA2961F8AC`)
**Source validation:** `imported`

## When to use

- DNS stego
- ICMP stego
- pcap

## Steps

### 1. Profile the capture

Identify protocols, endpoints, and unusual packet sizes/timing.

```bash
tshark -r capture.pcap -z io,phs -q
```

**Expected:** A traffic profile.

### 2. Extract payloads

Dump DNS queries/TXT and ICMP data fields; order by timestamp/sequence.

```bash
tshark -r capture.pcap -Y dns -T fields -e dns.qry.name
```

**Expected:** Encoded chunks.

### 3. Decode/reassemble

Concatenate chunks, Base32/Base64-decode, and apply XOR if a key is disclosed.

**Expected:** Payload bytes.

### 4. Validate

Check the flag format and document the channel.

**Expected:** Flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
