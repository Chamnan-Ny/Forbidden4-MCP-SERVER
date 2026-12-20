---
id: misc-zigbee-thread-matter-zwave
name: Zigbee, Thread, Matter, and Z-Wave protocol analysis
description: "Decode 802.15.4/Zigbee, Thread, Matter, and Z-Wave captures and device artifacts; derive network keys, reconstruct commissioning/pairing, enumerate clusters/commands, and analyze replay or spoofing risks in a lab."
category: misc
triggers: ["zigbee", "thread", "matter", "z-wave", "zwave", "802.15.4", "zigbee2mqtt", "smart home", "commissioning", "network key"]
tools: ["python3"]
optional_tools: ["python3", "tshark", "wireshark", "zbdongle", "zigbee2mqtt", "zwave-js", "scapy"]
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
source_url: "https://csa-iot.org/all-solutions/zigbee/"
source_license: "Reference-documentation"
---
# Zigbee, Thread, Matter, and Z-Wave protocol analysis

Use for authorized smart-home/IoT captures, network dumps, or device artifacts.

## Workflow

1. **Identify the stack and channel.** Zigbee/Thread use IEEE 802.15.4 (2.4 GHz channels 11-26; Thread channel/TLVs in MLE); Matter runs over Thread/Wi-Fi/Ethernet with mDNS commissioning and CASE/PASE sessions; Z-Wave uses 868/908/921 MHz ITU-T G.9959 frames with home ID/node ID and S0/S2 encapsulation. Determine channel, PAN ID, extended PAN ID, short/extended addresses, and capture encryption state.
2. **Recover or use network keys.** For Zigbee inspect trust-center key transport/`Network Key` updates or device backup; for Thread derive network key from border-agent/commissioner dataset if supplied; for Z-Wave use S0/S2 keys from controller backup/pairing trace. For Matter inspect onboarding codes, spake2+ commissioning data, certificates, ACLs, and group keys from device backups.
3. **Decode protocol layers.** Zigbee: APS/ZCL clusters (0x0006 On/Off, 0x0008 Level, 0x0300 Color, 0x0402 Temperature, 0x0500 IAS Zone), ZDO, touchlink/commissioning. Thread: MLE/CoAP/6LoWPAN/ICMPv6, network data/TLVs. Matter: interaction model (invoke/read/write/subscribe), cluster/command/attribute IDs, ACL. Z-Wave: command classes, security encapsulation, S2 nonce.
4. **Find security flaws.** Look for default/weak keys, unauthenticated commissioning, permit-join windows, replayable unencrypted commands, insecure Z-Wave S0, group-key leakage, and over-privileged Matter ACLs. Test only against a lab coordinator/device.
5. **Evidence.** Record channel/PAN/addresses, key source, decrypted commands with timestamps, cluster/command IDs, and the resulting controlled device state or marker. Never transmit on RF outside a shielded lab.

## Research basis

- Primary reference: https://csa-iot.org/all-solutions/zigbee/ and https://csa-iot.org/all-solutions/matter/
- Secondary reference: https://www.threadgroup.org/ and https://www.silabs.com/documents/public/user-guides/ (Zigbee/Thread tooling)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"zigbee", b"thread", b"matter", b"z-wave", b"zwave", b"802.15.4", b"panid", b"network key", b"cluster"]
hits = [t.decode() for t in terms if t in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "iot_wireless_signals:", hits)
print("next: identify channel/PAN/keys, decode ZCL/MLE/Matter interaction or Z-Wave command classes")
```
