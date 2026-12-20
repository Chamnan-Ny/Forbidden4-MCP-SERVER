---
id: forensics-ot-ics-protocol-pcap
name: OT/ICS protocol forensics (Modbus, DNP3, S7comm, CIP, BACnet)
description: "Analyze industrial control pcaps and Zeek logs to reconstruct Modbus, DNP3, S7comm, EtherNet/IP-CIP, BACnet, and OPC UA operations, setpoint changes, and attacker timeline."
category: forensics
triggers: ["modbus", "dnp3", "s7comm", "s7comm-plus", "ethernet/ip", "cip protocol", "bacnet", "opc ua", "scada", "plc pcap", "ics pcap", "ot pcap", "industrial control"]
tools: ["python3"]
optional_tools: ["python3", "tshark", "wireshark", "zeek", "zkg"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 90
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, cloudtrail-reconstruct-an-attacker-session-from-a-cold-event-dump]
references: [skill:forensics-category-overview, skill:cloudtrail-reconstruct-an-attacker-session-from-a-cold-event-dump]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.nist.gov/publications/digital-forensics-and-incident-response-dfir-framework-operational-technology-ot"
source_license: "Reference-documentation"
---
# OT/ICS protocol forensics (Modbus, DNP3, S7comm, CIP, BACnet)

Use for industrial control pcaps, Zeek ICS logs, or PCAP artifacts from an authorized lab/CTF.

## Workflow

1. **Inventory protocols and endpoints.** Identify industrial protocols by port and payload, not port alone: Modbus/TCP 502, DNP3 20000, S7comm/COTP 102, EtherNet/IP-CIP 44818/2222, BACnet 47808, OPC UA 4840, IEC-104 2404. List client/server pairs, unit IDs, and capture time bounds.
2. **Decode operations.** With tshark/Zeek or manual parsing, extract function codes and objects: Modbus write coil/register (5/6/15/16), mask write (22), read/write multiple (23), diagnostics; DNP3 select/operate/CROB, class scans, analog outputs; S7comm read/write variable, cold/warm stop, upload/download program blocks; CIP tag writes; BACnet WriteProperty and priority; OPC UA Write/Browse/Call.
3. **Build the physical-effect timeline.** Map register/coil/setpoint addresses to process meanings if a map/DBC/ladder logic is provided. Track value transitions, first/last write, repeated writes, and attacker IPs. Include PLC mode changes, program downloads, and alarm suppression.
4. **Correlate and verify.** Compare against operator workstation logs, baseline values, and challenge description. Flag commands that could change safety/process state. Use packet numbers, timestamps, source/destination, function code, address, and decoded value as evidence.
5. **Zeek ICSNPP path.** If Zeek logs are present, join `conn.log` UID with `modbus.log`, `modbus_detailed.log`, `dnp3_control.log`, `s7comm_upload_download.log`, `cip.log`, and `bacnet_property.log` to reconstruct the same timeline.

## Guardrails

Analyze offline captures; never replay writes to real OT equipment. Treat captured process data as sensitive.

## Research basis

- Primary reference: https://www.nist.gov/publications/digital-forensics-and-incident-response-dfir-framework-operational-technology-ot (NIST IR 8428)
- Secondary reference: https://www.cisa.gov/resources-tools/services/ics-network-protocol-parsers
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:4_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"modbus", b"dnp3", b"s7comm", b"cotp", b"ethernet/ip", b"cip", b"bacnet", b"opc", b"plc"]
hits = [term.decode() for term in terms if term in lower]
ports = [port for port in [b"\x01\xf6", b"\x00\x66", b"\xaf\x12", b"\xba\xc0", b"\x4e\x20"] if port in data]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "text_signals:", hits, "port_byte_hits:", len(ports))
print("next: tshark -r capture.pcap -Y 'modbus || dnp3 || s7comm || cip || bacnet' -V")
```
