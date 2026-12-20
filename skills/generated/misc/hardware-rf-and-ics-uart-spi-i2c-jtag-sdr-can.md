---
id: hardware-rf-and-ics-uart-spi-i2c-jtag-sdr-can
name: Hardware, RF, and ICS — UART/SPI/I2C/JTAG/SDR/CAN
description: Debug interfaces, firmware extraction, SDR/IQ, ADS-B/LoRa, CAN/SCADA, and side-channel basics.
category: misc
triggers: [hardware, uart, spi, i2c, sdr, can, ics, jtag]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-hardware-rf-and-ics-uart-spi-i2c-jtag-sdr-can
source_type: technique
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [logic analyzer, Saleae, RTL-SDR, CANable]
---
# Hardware, RF, and ICS — UART/SPI/I2C/JTAG/SDR/CAN

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-hardware-rf-and-ics-uart-spi-i2c-jtag-sdr-can.json` (`TECH-C4B4E8DE20767BE8`)
**Source validation:** `imported`

## When to use

- hardware
- UART
- SPI
- I2C
- SDR
- CAN

## Steps

### 1. Identify interfaces

Inspect boards for UART/SPI/I2C/JTAG headers and RF/CAN transceivers.

**Expected:** A hardware interface map.

### 2. Capture/decode

Use logic analyzers/SDR/CAN tools to capture traffic and decode protocols.

```bash
logic2 capture
rtl_sdr -f 1090M -s 2M out.iq
```

**Expected:** Captured signals/frames.

### 3. Extract firmware/data

Dump flash via SPI/JTAG or decode RF payloads; analyze with binwalk.

**Expected:** Firmware/payload.

### 4. Validate

Recover the flag/key and document the interface.

**Expected:** Flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
