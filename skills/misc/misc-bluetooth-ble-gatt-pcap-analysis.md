---
id: misc-bluetooth-ble-gatt-pcap-analysis
name: Bluetooth LE/GATT capture and protocol analysis
description: "Decode Bluetooth LE HCI/LL/ATT/GATT captures, enumerate services and handles, analyze pairing/encryption, and reconstruct reads/writes/notifications for authorized BLE CTF targets."
category: misc
triggers: ["bluetooth", "ble", "gatt", "gatttool", "hci", "bluetooth pcap", "btle", "ble capture", "nrf", "gatt handle"]
tools: ["python3"]
optional_tools: ["python3", "tshark", "wireshark", "btlejack", "gatttool", "bluetoothctl", "btmon", "bettercap"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, gap-misc-usb-hid]
references: [skill:misc-category-overview, skill:gap-misc-usb-hid]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.bluetooth.com/specifications/specs/"
source_license: "Reference-documentation"
---
# Bluetooth LE/GATT capture and protocol analysis

Use for authorized BLE packet captures, btmon/HCI logs, or a provided lab device/descriptor trace.

## Workflow

1. **Identify capture layers.** Determine linktype (HCI H4, HCI UART, Bluetooth LE LL=251, Nordic/btlejack), connection handles, device addresses (public/random), and whether traffic is encrypted. Parse advertising PDUs, scan requests/responses, connection requests, and feature exchanges.
2. **Map GATT.** Decode ATT opcodes: Exchange MTU (0x02/0x03), Find Information/By Type (0x04/0x06/0x08/0x10), Read/Read By Group/Blob (0x0A/0x0C/0x0E), Write Request/Command/Response (0x12/0x52/0x13), Prepare/Execute Write (0x16/0x18/0x19), Handle Value Notification/Indication (0x1B/0x1D), Error Response (0x01). List services (0x1800 Generic Access, 0x1801 GATT, 0x180A Device Information, custom UUIDs), characteristics, handles, and flags.
3. **Pairing and encryption.** Inspect SMP pairing request/response, legacy vs LE Secure Connections, IO capabilities, auth requirements, pairing failed reasons, LTK/IRK distribution, and LL_ENC_REQ/START_ENC. If keys are supplied, decrypt with Wireshark/btlejack; otherwise analyze plaintext control traffic and metadata.
4. **Reconstruct application protocol.** Reassemble fragmented ATT/GATT payloads, decode value formats (hex/ASCII/protobuf/JSON), correlate writes with notifications, and identify flags/keys in handle values, device name, manufacturer data, or custom service. For CTF hardware, reproduce reads/writes only in a lab simulator.
5. **Evidence.** Record capture offset/frame, connection handle, ATT opcode, UUID/handle, value, pairing state, and decrypted status. Note address privacy/randomization and any missing pairing keys.

## Research basis

- Primary reference: https://www.bluetooth.com/specifications/specs/ (Core Specification - LE/ATT/GATT/SMP)
- Secondary reference: https://wiki.wireshark.org/Bluetooth and https://btlejack.readthedocs.io/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:1_000_000] if path.is_file() else b""
lower = data.lower()
terms = [term.decode() for term in [b"gatt", b"att", b"hci", b"btle", b"bluetooth", b"0x1800", b"handle"] if term in lower]
opcodes = sorted({byte for byte in data if byte in {0x01, 0x02, 0x03, 0x04, 0x06, 0x08, 0x0A, 0x0C, 0x0E, 0x12, 0x13, 0x16, 0x18, 0x19, 0x1B, 0x1D, 0x52}})
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "ble_signals:", terms, "candidate_att_opcodes:", [hex(x) for x in opcodes[:20]])
print("next: inspect linktype/connection handles, map GATT services/handles, check SMP pairing/LTK")
```
