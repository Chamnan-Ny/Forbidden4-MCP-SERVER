---
id: misc-hardware-rf-sdr-ics-pipeline
name: Hardware, RF/SDR, and ICS protocol pipeline
description: "Decode and exploit hardware interfaces, SDR captures, logic analyzers, wireless protocols, CAN/Modbus/S7, UART/JTAG/SPI/I2C, and replayable signals."
category: misc
triggers: ["sdr", "rf", "iq file", "uart", "jtag", "spi", "i2c", "can bus", "modbus", "dnp3", "plc", "logic analyzer", "wireless", "wifi", "bluetooth", "ble", "zigbee", "rfid", "nfc", "ics"]
tools: ["python3"]
optional_tools: ["python3", "ffmpeg", "sox", "minimodem", "fldigi", "wireshark", "tshark", "logic2", "sigrok-cli", "can-utils", "openocd"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, hardware-rf-and-ics-uart-spi-i2c-jtag-sdr-can]
references: [skill:misc-category-overview, skill:hardware-rf-and-ics-uart-spi-i2c-jtag-sdr-can]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# Hardware, RF/SDR, and ICS protocol pipeline

Use for IQ captures, logic analyzer dumps, wireless captures, embedded bus
traces, or ICS/SCADA challenge artifacts in an authorized lab.

## Workflow

1. **Identify physical layer**: file format/sample rate/center frequency/IQ
   encoding, modulation (ASK/OOK/FSK/PSK/GFSK/OFDM), bit rate, sync/preamble,
   framing, CRC; for logic captures identify channels/voltage/protocol.
2. **Signal decode**: inspect spectrogram/waterfall, filter/demodulate in
   Python/GNU Radio/URH or CLI tools, slice symbols, decode line coding
   (NRZ/manchester/4b5b), test byte order and CRC; compare repeated
   transmissions to isolate state/rolling counters.
3. **Embedded buses**: UART (baud/parity), JTAG/SWD boundary scan, SPI flash
   read, I2C register map, CAN arbitration/ISO-TP, Modbus/DNP3/S7comm function
   codes; reconstruct request/response semantics and identify unsafe operations.
4. **Wireless**: Wi-Fi handshake/PMKID/WPS/Enterprise, BLE GATT write/notify,
   Zigbee/Thread/Matter/LoRaWAN/Z-Wave frame fields; only capture/replay in
   authorized lab, not public spectrum.
5. **Verify**: decoded payload passes CRC/checksum and produces a coherent
   flag/message or reproduces device behavior; record capture offset/frame.

## Guardrails

Never transmit on public spectrum or interact with third-party devices. Use
shielded/authorized lab equipment or offline analysis only.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["iq", "wav", "sub", "ghz", "mhz", "can", "modbus", "dnp3", "uart", "jtag", "spi", "i2c", "ble", "wifi", "zigbee", "nfc", "pcap"]
optional = ["python3", "ffmpeg", "sox", "minimodem", "fldigi", "wireshark", "tshark", "logic2", "sigrok-cli", "can-utils", "openocd"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
