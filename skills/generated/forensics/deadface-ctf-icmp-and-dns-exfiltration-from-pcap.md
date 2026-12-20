---
id: deadface-ctf-icmp-and-dns-exfiltration-from-pcap
name: Deadface CTF — ICMP and DNS exfiltration from pcap
description: Two pcap exfiltration patterns: ICMP payloads carrying ordered Base64 chunks, and DNS queries carrying Base32 chunks to a C2 domain with an XOR key disclosed in a decoy HTTP config. Conversation summarization separates decoys from the real channel.
category: forensics
triggers: [pcap, icmp exfil, dns exfil, base64, base32, xor, deadface, ctf, icmp, dns]
tools: [tshark, Wireshark, Python]
artifacts: [.pcap]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: forensics-tech-deadface-ctf-icmp-and-dns-exfiltration-from-pcap-7cd424b8
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Deadface CTF — ICMP and DNS exfiltration from pcap

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-tech-deadface-ctf-icmp-and-dns-exfiltration-from-pcap-7cd424b8.json` (`TECH-D518C52EAF6B1EAE`)
**Source validation:** `imported`

## When to use

- pcap
- ICMP exfil
- DNS exfil
- base64
- base32
- XOR

## Steps

### 1. Summarize conversations

Group packets by IP pair and protocol to find the real C2/exfil conversation among decoy traffic.

```bash
tshark -r capture.pcap -q -z conv,ip
```

**Expected:** A ranked conversation list.

### 2. Inspect payload metadata

Follow TCP streams and inspect HTTP headers/user-agents for encoded hints; decode base64 decoys to rule them out.

**Expected:** A real-vs-decoy assessment.

### 3. Reassemble DNS/ICMP chunks

Filter DNS queries for the C2 domain or ICMP payloads, order the chunk labels, concatenate, then base32/base64-decode (XOR first if a key is disclosed).

```bash
tshark -r capture.pcap -Y 'dns.qry.name contains "deadface-c2"' -T fields -e dns.qry.name
```

**Expected:** The exfiltrated payload.

### 4. Validate the flag

Decode the final bytes and check the expected flag format.

**Expected:** The flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
