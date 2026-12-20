---
id: gap-forensics-network-flows
name: Network flow and protocol analysis
description: Summarize conversations, protocols, and suspicious flows in a capture.
category: forensics
triggers: [network flows, pcap, conversations, protocols]
tools: [tshark, strings]
artifacts: [.pcap, .pcapng]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, challenge-the-return-of-the-yeti-thm-advent-of-cyber-23-side-quest-1-difficulty-hard-9ca662]
references: [skill:forensics-category-overview, skill:challenge-the-return-of-the-yeti-thm-advent-of-cyber-23-side-quest-1-difficulty-hard-9ca662]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Network flows

## Steps

### 1. Summarize protocols and conversations

```bash
tshark -r "{attachment}" -q -z io,phs 2>/dev/null | head -80
tshark -r "{attachment}" -q -z conv,ip 2>/dev/null | head -80
```

### 2. Find unusual endpoints

```bash
tshark -r "{attachment}" -T fields -e ip.src -e ip.dst -e tcp.dstport -e udp.dstport 2>/dev/null \
  | sort | uniq -c | sort -rn | head -40
strings -a "{attachment}" | grep -aE 'flag\{|http|dns' | head -40
```

## Expected

A suspicious conversation/protocol carrying the flag.
