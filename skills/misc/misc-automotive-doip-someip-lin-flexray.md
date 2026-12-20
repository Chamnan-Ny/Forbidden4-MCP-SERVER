---
id: misc-automotive-doip-someip-lin-flexray
name: Automotive Ethernet DoIP, SOME/IP, LIN, and FlexRay
description: "Analyze automotive Ethernet DoIP/SOME/IP, CAN-FD, LIN, and FlexRay captures and ECU artifacts; decode service IDs, IDs, payloads, diagnostics, and replay-safe lab interactions."
category: misc
triggers: ["doip", "someip", "some/ip", "automotive ethernet", "lin bus", "flexray", "can fd", "ecu", "diagnostic", "uds over ip", "gptp"]
tools: ["python3"]
optional_tools: ["python3", "tshark", "wireshark", "candump", "can-isotp", "udsoncan", "scapy"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, misc-hardware-rf-sdr-ics-pipeline]
references: [skill:misc-category-overview, skill:misc-hardware-rf-sdr-ics-pipeline]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.autosar.org/standards/"
source_license: "Reference-documentation"
---
# Automotive Ethernet DoIP, SOME/IP, LIN, and FlexRay

Use for authorized vehicle-lab captures, ECU dumps, or automotive CTF artifacts.

## Workflow

1. **Identify bus/protocol.** Ethernet captures may carry DoIP (TCP/UDP 13400, ISO 13400), SOME/IP (UDP/TCP 30490 or configured ports), gPTP (1588), or UDS-over-IP; CAN-FD uses 64-byte frames; LIN is low-speed single-wire master/slave with PID/checksum; FlexRay uses static/dynamic slots and cycle numbers. Check linktype/ports, headers, and DBC/LDF/ARXML/Fibex definitions.
2. **Decode DoIP and UDS.** DoIP payload types include vehicle announcement/identification, routing activation request/response, diagnostic message (source/target address + UDS payload), and diagnostic message ACK/NACK. Reassemble UDS sessions (`10`, `22`, `27` seed/key, `2E`, `31`, `3E`) and correlate with CAN/LIN gateway frames.
3. **Decode SOME/IP.** Header has service ID, method/event ID, client/server IDs, session ID, protocol version, interface version, message type (request/response/notification/TP), return code, payload; handle TP segmentation and SOME/IP-SD service discovery. Map services/methods, event subscriptions, and serialized payload fields from ARXML/Fibex.
4. **Analyze LIN/FlexRay/CAN-FD.** Decode LDF/DBC signals, master schedule, NAD/PID/checksum, and diagnostics; for FlexRay inspect cycle/slot/frame headers and payloads. Look for security-relevant signals (door, brake, gear, speed, diagnostics) and seed/key algorithms in firmware.
5. **Verify in lab.** Reproduce or decode a diagnostic exchange/telemetry sequence using a simulator or supplied capture, prove the extracted state/marker, and record IDs, timestamps, payload hex, service/method IDs, and DBC/LDF signals. Never send writes to real vehicles.

## Research basis

- Primary reference: https://www.autosar.org/standards/ (SOME/IP and Adaptive/Classic Platform specifications)
- Secondary reference: https://www.iso.org/standard/74785.html (DoIP overview) and https://docs.kernel.org/networking/can.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"someip", b"doip", b"lin", b"flexray", b"can", b"uds", b"arxml", b"fibex", b"dbc"]
hits = [t.decode() for t in terms if t in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "automotive_signals:", hits)
print("next: inspect linktype/ports, decode DoIP/SOME/IP headers or DBC/LDF signals")
```
