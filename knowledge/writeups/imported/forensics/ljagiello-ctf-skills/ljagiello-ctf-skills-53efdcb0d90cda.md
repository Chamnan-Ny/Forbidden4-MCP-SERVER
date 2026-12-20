# CTF Forensics - Peripheral Capture Analysis - GBA USB URB INTERRUPT Framebuffer Extraction (hxp 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D313A85F8E55BEDD`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/peripheral-capture.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/peripheral-capture.md#usb-hid-mousepen-drawing-recovery-ehax-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A Lego EV3-over-Bluetooth capture contains RFCOMM frames whose payloads are EV3 direct commands. Packets are 32–34 bytes long, have an 8-byte RFCOMM header, and carry an order byte plus a group_number byte that together reorder into a coherent binary. Reassemble by (1) filtering btrfcomm in Wireshark, (2) sorting packets first by group_number then by order, and (3) concatenating the data fields after the header.

## Concept

A Lego EV3-over-Bluetooth capture contains RFCOMM frames whose payloads are EV3 direct commands. Packets are 32–34 bytes long, have an 8-byte RFCOMM header, and carry an order byte plus a group_number byte that together reorder into a coherent binary. Reassemble by (1) filtering btrfcomm in Wireshark, (2) sorting packets first by group_number then by order, and (3) concatenating the data fields after the header.

## Objective

Apply the documented USB HID Keyboard Arrow Key Navigation Tracking (HackIT 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- (Painter): PCAP contains USB HID interrupt transfers from a mouse/pen device. Drawing data encoded as relative movements with multiple draw modes.
- USB HID Mouse/Pen Drawing Recovery (EHAX 2026)
- USB keyboard captures contain HID scan codes that map to keystrokes. Decode the capture to reconstruct typed text.
- USB HID Keyboard Capture Decoding (EKOPARTY CTF 2016)
- (Ghost in the Machine): A pcap of USB keyboard traffic contains host-to-device packets with alternating 0x01/0x03 values controlling the Caps Lock LED state. Timing differences bet
- USB Keyboard LED Morse Code Exfiltration (BITSCTF 2017)
- USB HID keyboard traffic from an Apple Keyboard requires tracking arrow key navigation. Decode HID keycodes using the USB HID usage table. Modifier byte 0x02 = Shift (uppercase). T
- USB HID Keyboard Arrow Key Navigation Tracking (HackIT 2017)
- A Lego EV3-over-Bluetooth capture contains RFCOMM frames whose payloads are EV3 direct commands. Packets are 32–34 bytes long, have an 8-byte RFCOMM header, and carry an order byte
- Bluetooth RFCOMM Packet Reassembly (HITCON 2018)
- pcap contains USB URB_INTERRUPT packets from a Game Boy Advance debug adapter. The GBA framebuffer is 240 × 160 at RGB565 (2 bytes/pixel = 76 800 bytes). Block type 6 carries memor
- GBA USB URB INTERRUPT Framebuffer Extraction (hxp 2018)

## Tools

python, tshark, wireshark

## Phases

### analysis: Recognize GBA USB URB INTERRUPT Framebuffer Extraction (hxp 2018)

pcap contains USB URB_INTERRUPT packets from a Game Boy Advance debug adapter. The GBA framebuffer is 240 × 160 at RGB565 (2 bytes/pixel = 76 800 bytes). Block type 6 carries memory dumps; split each packet's payload into the framebuffer grid and convert RGB565 to 8-bit RGB tuples.

### exploitation: GBA USB URB INTERRUPT Framebuffer Extraction (hxp 2018)

Apply the documented gba usb urb interrupt framebuffer extraction (hxp 2018) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
from scapy.all import rdpcap
pkts = [p for p in rdpcap('cap.pcap') if p.haslayer('Raw')]
img = Image.new('RGB', (240, 160))
for p in pkts:
    if p.Raw.load[3] == 0x06:        # type 6 = memory dump
        data = p.Raw.load[4:]
        for i in range(76800 // 2):
            rgb = int.from_bytes(data[2*i:2*i+2], 'little')
            r = (rgb & 0xF800) >> 8
            g = (rgb & 0x07E0) >> 3
            b = (rgb & 0x001F) << 3
            img.putpixel((i % 240, i // 240), (r, g, b))
img.save('screen.png')
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/peripheral-capture.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/peripheral-capture.md#usb-hid-mousepen-drawing-recovery-ehax-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/peripheral-capture.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/peripheral-capture.md#usb-hid-keyboard-capture-decoding-ekoparty-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/peripheral-capture.md#usb-keyboard-led-morse-code-exfiltration-bitsctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/peripheral-capture.md#usb-hid-keyboard-arrow-key-navigation-tracking-hackit-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/peripheral-capture.md#bluetooth-rfcomm-packet-reassembly-hitcon-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/peripheral-capture.md#gba-usb-urb-interrupt-framebuffer-extraction-hxp-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
