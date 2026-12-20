---
id: gap-misc-usb-hid
name: USB HID capture
description: Decode USB keyboard/mouse traffic from a pcap or USBPcap capture.
category: misc
triggers: [usb, hid, keyboard, usbpcap]
tools: [tshark, strings]
artifacts: [.pcap, .pcapng, .pcapng.gz]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-cap-9e6c7f]
references: [skill:misc-category-overview, skill:challenge-cap-9e6c7f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# USB HID

## Steps

### 1. Dump HID data

```bash
tshark -r "{attachment}" -Y 'usbhid.data' -T fields -e usbhid.data 2>/dev/null | head -100
tshark -r "{attachment}" -T fields -e usb.capdata 2>/dev/null | head -100
```

### 2. Scan raw strings

```bash
strings -a "{attachment}" | grep -aE 'flag|keyboard|mouse' | head -40
```

## Expected

HID keycodes that decode to typed text or the flag.
