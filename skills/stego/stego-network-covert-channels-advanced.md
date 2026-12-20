---
id: stego-network-covert-channels-advanced
name: Network covert-channel decoding beyond DNS
description: "Decode covert channels in PCAPs and network logs: DNS/ICMP labels, HTTP headers/cookies/paths, TLS SNI, timing, packet size/order, and QUIC/other fields."
category: stego
triggers: ["covert channel", "dns tunnel", "icmp tunnel", "dns exfiltration", "timing channel", "packet length", "sni", "http exfil", "quic covert", "network stego"]
tools: ["python3"]
optional_tools: ["tshark", "python3", "scapy", "zeek"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [stego-category-overview, network-steganography-dns-and-icmp]
references: [skill:stego-category-overview, skill:network-steganography-dns-and-icmp]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Network covert-channel decoding beyond DNS

Use when a capture looks ordinary but timing, packet fields, or protocol
metadata carry the payload.

## Workflow

1. **Baseline/diff**: identify which protocol/field is anomalous relative to
   normal traffic: long DNS labels/subdomains, ICMP payloads, HTTP headers/
   cookies/paths, TLS SNI/cert fields, TCP sequence/window/IP ID/TTL, packet
   length parity, inter-arrival timing, QUIC/WebSocket metadata.
2. **Extract ordered symbols**: isolate the carrier (client->server vs
   server->client), preserve timestamp/sequence order, decode encoding
   (base32/base64/hex/ASCII/bitstream) and handle packet loss/reordering.
3. **Timing/length channels**: compute histograms/deltas, map two-level or
   multi-level symbols to bits/bytes, account for retransmits and jitter; test
   candidate thresholds and validate against known magic/checksum.
4. **Protocol-specific**: DNS label exfil (split/reorder by query sequence),
   ICMP echo payload, TLS SNI chunking, HTTP header name/value ordering, QUIC
   frame metadata; write a compact decoder for the exact field.
5. **Validate**: decoded file must have coherent format/flag pattern or checksum;
   keep a frame-to-byte mapping as evidence.

## Guardrails

Analyze captures offline. If a live covert channel is involved, stay within
the authorized lab and do not contact third-party infrastructure.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["pcap", "dns", "icmp", "sni", "quic", "cookie", "user-agent", "header", "query", "label", "timing", "packet"]
optional = ["tshark", "python3", "scapy", "zeek"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
