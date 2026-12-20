---
name: icmp-covert-channel
description: Extract ICMP payloads and packet-field covert channels from a capture.
category: stego
triggers: [icmp, covert channel, packet stego, ping, payload]
tools: [tshark, xxd, strings]
artifacts: [.pcap, .pcapng, .cap]
requires: [attachment]
auto: true
trusted: true
priority: 78
network: false
validation: tested
source_playbook: p1-icmp-tcp-covert-channels-and-packet-level-stego
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-ecb-08f02c]
references: [skill:stego-category-overview, skill:challenge-ecb-08f02c]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# ICMP covert channel extraction

Converted from `p1-icmp-tcp-covert-channels-and-packet-level-stego`. Use when a
capture contains ICMP traffic or the description mentions ping/covert channels.

## Steps

### 1. Dump ICMP payloads as hex

```bash
tshark -r "{attachment}" -Y icmp -T fields -e data 2>/dev/null | tr -d ':\n' | head -c 200000
```

### 2. Decode the hex payloads

```bash
tshark -r "{attachment}" -Y icmp -T fields -e data 2>/dev/null \
  | tr -d ':\n' \
  | xxd -r -p 2>/dev/null \
  | strings -a -n 3 | head -100
```

### 3. Scan the capture directly

```bash
strings -a -n 4 "{attachment}" 2>/dev/null | grep -aE 'flag|ctf|secret|token|\{' | head -60 || true
```

## Expected

The ICMP payload, or the decoded packet-field channel, contains readable text
or the flag.

## Failure modes

- No ICMP: check TCP options, sequence numbers, DNS, or timing channels.
- Payload split across packets: order by frame time and concatenate before decoding.
- Encrypted payload: look for a key or a second-stage decoder in the challenge.
