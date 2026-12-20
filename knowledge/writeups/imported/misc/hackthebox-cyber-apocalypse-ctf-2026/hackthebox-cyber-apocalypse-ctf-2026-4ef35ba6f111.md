# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E604CD761B11039`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: hardware/What the Shard Displayed/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/hardware/What%20the%20Shard%20Displayed/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

What the Shard Displayed 13th July 2026 Prepared By: TeslaPulse Challenge Author(s): TeslaPulse Difficulty: Medium

## Concept

What the Shard Displayed 13th July 2026 Prepared By: TeslaPulse Challenge Author(s): TeslaPulse Difficulty: Medium

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Prerequisites

- Install: pip install pillow

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reading a logic-analyzer capture (sigrok / PulseView).
- I²C decoding: addressing and read/write direction.
- Familiarity with (or willingness to learn) SSD1306 display data flow.

## Tools

python, file

## Phases

### flag_recovery: Getting the flag

You already added the I²C decoder in Enumeration; now export what it decoded — right-click the decoder's Address/Data row and choose *Export all annotations for this row*, saving the file as annotations.txt. Every transaction is written out as its address line followed by each byte on the wire (the Write and ACK lines are bus housekeeping, which the script ignores): The decoder has already recovered the bus, so the script only has to keep the writes to the display, peel off the control byte, rea

Documented artifact:
1353214-1353361 I²C: Address/Data: Address write: 3C
1353361-1353382 I²C: Address/Data: Write
1353382-1353403 I²C: Address/Data: ACK
1353403-1353572 I²C: Address/Data: Data write: 00
1353572-1353593 I²C: Address/Data: ACK
1353593-1353761 I²C: Address/Data: Data write: AE

**Expected:** show it first, before you ever squint at the flag.

### flag_recovery: Getting the flag (command 2)

You already added the I²C decoder in Enumeration; now export what it decoded — right-click the decoder's Address/Data row and choose *Export all annotations for this row*, saving the file as annotations.txt. Every transaction is written out as its address line followed by each byte on the wire (the Write and ACK lines are bus housekeeping, which the script ignores): The decoder has already recovered the bus, so the script only has to keep the writes to the display, peel off the control byte, rea

```python
#!/usr/bin/env python3
# what_the_shard_displayed - reconstruct the OLED frames from the I2C bus.
# Input: PulseView I2C-decoder annotations (the "Address write" / "Data write" lines).
# Output: one PNG per frame; the flag is legible on the flag frame (read it off there).
import re, sys
from PIL import Image

OLED_ADDR = 0x3C          # the SSD1306 display; 0x50 (EEPROM) and 0x68 (RTC) are decoys
W, H = 128, 64

# 1. Walk the transactions; keep the data bytes of each WRITE to the display.
writes, current = [], None
for line in open(sys.argv[1]):
    addr = re.search(r"Address (write|read): ([0-9A-Fa-f]+)", line)
    data = re.search(r"Data write: ([0-9A-Fa-f]+)", line)
    if addr:                                      # a new transaction starts
        to_oled = addr.group(1) == "write" and int(addr.group(2), 16) == OLED_ADDR
        current = [] if to_oled else None
        if current is not None:
            writes.append(current)
    elif "Stop" in line:
        current = None
    elif data and current is not None:
        current.append(int(data.group(1), 16))

# 2. Each write is [control byte][payload]. 0x40 = pixel data (reassembled across the 16-byte
#    chunks); 0x00 = commands, and a column-window reset (0x21) marks the boundary between frames.
frames, pixels = [], bytearray()
for data in writes:
    if not data:
        continue
    control, body = data[0], data[1:]
    if control == 0x40:
        pixels.extend(body)
    elif control == 0x00 and 0x21 in body and pixels:
        frames.append(bytes(pixels)); pixels = bytearray()
if pixels:
    frames.append(bytes(pixels))

# 3. Unpack each 1024-byte framebuffer and render it. Horizontal addressing packs the display as
#    128 columns x 8 pages; each byte is a vertical run of 8 pixels, LSB = top:
#        pixel(x, y) = bit (y % 8) of buf[(y // 8) * 128 + x]
for i, buf in enumerate(frames):
    img = Image.new("1", (W, H))
    for y in range(H):
        for x in range(W):
            img.putpixel((x, y), (buf[(y // 8) * W + x] >> (y % 8)) & 1)
    img.resize((W * 8, H * 8), Image.NEAREST).save("frame_%d.png" % i)
    print("frame %d: %d bytes -> frame_%d.png" % (i, len(buf), i))

print("Open the PNGs; the flag is the frame in <REDACTED_FLAG>")
```

**Expected:** show it first, before you ever squint at the flag.

### flag_recovery: Getting the flag (command 3)

You already added the I²C decoder in Enumeration; now export what it decoded — right-click the decoder's Address/Data row and choose *Export all annotations for this row*, saving the file as annotations.txt. Every transaction is written out as its address line followed by each byte on the wire (the Write and ACK lines are bus housekeeping, which the script ignores): The decoder has already recovered the bus, so the script only has to keep the writes to the display, peel off the control byte, rea

```bash
pip install pillow
python3 solve.py annotations.txt
```

**Expected:** show it first, before you ever squint at the flag.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `hardware/What the Shard Displayed/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/hardware/What%20the%20Shard%20Displayed/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
