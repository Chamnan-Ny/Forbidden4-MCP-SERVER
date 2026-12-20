---
id: forensics-advanced-pcap-custom-protocol
name: Advanced PCAP: custom protocols, reassembly, and decryption
description: "Reverse and decode custom binary/text protocols in captures, including TCP/UDP stream reassembly, TLS keylogs, USB HID, SMB/Kerberos, and packet-level carving."
category: forensics
triggers: ["pcap", "pcapng", "custom protocol", "protocol reverse", "tshark", "wireshark", "reassembly", "usb hid", "tls keylog", "quic", "smb", "kerberos"]
tools: ["python3"]
optional_tools: ["tshark", "wireshark", "tcpdump", "zeek", "scapy", "ngrep", "editcap"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 91
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, gap-forensics-custom-encrypted-protocol]
references: [skill:forensics-category-overview, skill:gap-forensics-custom-encrypted-protocol]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Advanced PCAP: custom protocols, reassembly, and decryption

Use when standard HTTP/DNS summaries are not enough and the flag lives in a
custom stream, fragmented/reordered transport, encrypted protocol, or peripheral
capture.

## Workflow

1. **Inventory**: capture format/link type, protocol hierarchy, conversations,
   endpoints, truncated packets, and relevant frame/stream IDs. Export objects
   and search for magic headers.
2. **Reassemble flows**: reconstruct TCP/UDP streams, handle retransmits,
   out-of-order/fragmented IP, tunnels, WebSocket upgrades, and multiplexed
   protocols. Index streams by client/server and flow direction.
3. **Decode known protocols**: TLS keylog/SSLKEYLOGFILE decryption; HTTP/2/3
   and QUIC metadata; SMB/NTLM/Kerberos tickets and hashes; USB HID reports
   (keyboard/mouse); CAN/Modbus/DNP3 payloads; SIP/RTP/extract audio.
4. **Unknown protocol inference**: identify framing (magic/length/opcode/
   sequence/checksum/endianness), correlate request/response pairs, diff
   sessions with controlled inputs, and test fields for XOR/base64/compression.
   Write a small Python dissector/decoder for the payload.
5. **Extract**: carve files/objects, recover transferred images/archives/keys,
   decode exfil streams (DNS labels, HTTP headers, timing), and validate hashes.
6. **Cross-check**: if a decoded payload is not printable, re-check framing,
   byte order, and whether transport/compression was applied twice.

## Evidence

Record frame numbers/stream IDs and the decoder code used; saved decoded
artifacts should have hashes and source offsets. Avoid claiming a decoded value
without a checksum/known-format validation.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["pcap", "http", "dns", "udp", "tcp", "tls", "quic", "usb", "can", "modbus", "smb", "kerberos", "websocket"]
optional = ["tshark", "wireshark", "tcpdump", "zeek", "scapy", "ngrep", "editcap"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
