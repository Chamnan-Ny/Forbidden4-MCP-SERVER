---
id: forensics-c2-protocol-detection-engineering
name: C2 protocol reverse engineering and detection engineering
description: "Reverse malware command-and-control traffic/protocols, extract beacon configuration, and turn behavior into Sigma/YARA/Suricata detections with false-positive checks."
category: forensics
triggers: ["c2 protocol", "command and control", "beaconing", "jitter", "malware config", "malleable c2", "ja3", "ja4", "dns tunneling", "detection rule"]
tools: ["python3"]
optional_tools: ["tshark", "zeek", "scapy", "yara", "sigma", "suricata", "python3", "dissect"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, challenge-sigma-4cab75]
references: [skill:forensics-category-overview, skill:challenge-sigma-4cab75]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# C2 protocol reverse engineering and detection engineering

Use when a sample/pcap/beacon transcript contains custom command-and-control
traffic and the flag or required report depends on decoding it.

## Workflow

1. **Extract raw conversations**: reassemble TCP/UDP/TLS metadata and HTTP
   request/response pairs; inspect host/path/headers/cookies/body sizes and
   timing. For encrypted traffic, look for keylog/config/key material recovered
   from the sample or memory.
2. **Reverse framing**: identify length/padding/encoding (base64, hex, gzip,
   XOR/RC4/AES), request IDs/job IDs, opcodes, sequence/ack fields, session
   registration, and polling cadence (sleep, jitter, idle intervals).
3. **Recover config**: beacon URLs/hosts, User-Agent/malleable profile,
   cryptographic keys/IV/salt, kill dates, watermark/campaign IDs; validate by
   decrypting an observed message or reproducing a beacon transform.
4. **Build detections**: write precise Sigma/YARA/Suricata rules around stable
   fields/transform patterns; test against benign traffic baseline and adjust
   to avoid false positives (legitimate CDNs, update checks, underscores).
5. **Report**: protocol message table, decoded flag/config, IOC list, rule
   tests, limitations.

## Guardrails

Do not contact live C2 infrastructure outside an authorized lab/sinkhole.
Prefer offline capture analysis and synthetic replay.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["beacon", "user-agent", "http", "dns", "tls", "ja3", "c2", "sleep", "jitter", "xor", "config", "malleable"]
optional = ["tshark", "zeek", "scapy", "yara", "sigma", "suricata", "python3", "dissect"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
