---
id: challenge-tshark-cheat-sheet-a7b765
name: tshark cheat sheet
description: Public write-up for tshark cheat sheet.
category: pwn
triggers: [tshark cheat sheet, general, unknown, tshark, cheat, sheet]
tools: [file, tshark]
artifacts: [.pcapng, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-bd2f4df93c06
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# tshark cheat sheet

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-bd2f4df93c06.json` (`TECH-F695C1A0A9B80136`)
**Source validation:** `imported`

## When to use

- tshark cheat sheet
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
tshark

# -i: interface (default: eth0)
tshark -i tun0
# --list-interface: List interfaces available
tshark --list-interfaces

# -r: Use a captured file
tshark -r example.pcapng

# Number of packets
tshark -r example.pcapng | wc -l

# Hex dump
tshark -r example.pcapng --hexdump all
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
# HTTP
tshark -Y 'http'

# ICMP
tshark -Y 'icmp'

# TCP/UDP
tshark -Y 'tcp'
tshark -Y 'udp'
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
tshark -Y 'ip.addr == 127.0.0.1'

# Source address
tshark -Y 'ip.src == 127.0.0.1'

# Destination address
tshark -Y 'ip.dst == 127.0.0.1'
```

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
tshark -r example.pcapng -T fields -e data -Y "ip.src == {target_ip} and ip.dst == {target_ip}" > data.txt
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
