---
id: misc-sdr-dvb-p25-lora-telemetry
name: SDR decoding for DVB, P25/TETRA, LoRa, and ACARS
description: "Analyze IQ captures and RF telemetry for DVB-S/T, P25/TETRA, LoRa/LoRaWAN, and ACARS/VDL2; select demodulation/decoders, validate CRC/framing, and extract payloads offline."
category: misc
triggers: ["dvb-s", "dvb-t", "p25", "tetra", "lora", "lorawan", "acars", "vdl2", "iq capture", "gnuradio", "satellite downlink", "sdr decode"]
tools: ["python3"]
optional_tools: ["python3", "gnuradio-companion", "uhd_find_devices", "inspectrum", "urh", "dsd", "op25", "gr-lora", "acarsdec", "dvb-t2", "ffmpeg"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, gap-misc-i2c-spi]
references: [skill:misc-category-overview, skill:gap-misc-i2c-spi]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.etsi.org/standards"
source_license: "Reference-documentation"
---
# SDR decoding for DVB, P25/TETRA, LoRa, and ACARS

Use for offline IQ captures, RF/SDR challenge files, or telemetry artifacts in authorized labs.

## Workflow

1. **Characterize the capture.** Identify format (WAV/raw complex float/int16, sigmf, GNU Radio), sample rate, center frequency, bandwidth, occupied spectrum, symbol rate, modulation, and preamble/sync. Use inspectrum/URH/FFT to locate carriers and bursts; verify sample endianness/IQ order.
2. **Select protocol path.** DVB-S/S2: QPSK/8PSK/16APSK, pilot blocks, convolutional/LDPC/BCH FEC, TS packets (`0x47` sync) -> dvbtools/gr-dvb; DVB-T/T2: OFDM, FFT size, guard interval, MPEG-TS. P25: C4FM/Phase I or II, sync word, voice/control, TSBK/PDU; TETRA: pi/4-DQPSK, training sequences, SDS. LoRa: CSS chirps, sync word, SF/BW/CR, header/CRC, dewhitening; LoRaWAN join/up/down frames, MIC/AES keys. ACARS/VDL2: AM-MSK/PSK 2400 bps or VDL2 D8PSK, CRC-16, frame payload.
3. **Decode and validate.** Use the appropriate offline decoder (gr-dvb, op25/dsd, gr-lora/LoRa packet decoder, acarsdec/dumpvdl2, URH) or implement symbol sync + framing in Python. Verify sync word, length, CRC/MIC, and packet sequence; handle FEC/interleaving and bit/byte order.
4. **Extract payload.** Reassemble frames/PDUs/MPEG-TS/messages, decode text/telemetry/audio, and look for hidden markers/keys/coordinates or a flag-bearing frame. For encrypted LoRaWAN, derive keys from captured join/AppKey/known session material in the challenge.
5. **Evidence.** Save capture metadata (sample rate, center freq, format), decoder settings, frame bytes/CRC check, payload text, and offset/timestamp. Receive-only: never transmit over RF.

## Research basis

- Primary reference: https://www.etsi.org/standards (DVB, TETRA, DECT standards)
- Secondary reference: https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-4/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:1_000_000] if path.is_file() else b""
lower = data.lower()
signals = [term.decode() for term in [b"dvb", b"p25", b"tetra", b"lora", b"acars", b"vdl2", b"mpeg", b"sigmf", b"gnuradio"] if term in lower]
print("artifact:", path.name, "suffix:", path.suffix, "size:", path.stat().st_size if path.is_file() else 0, "signals:", signals)
print("next: inspect spectrum/bandwidth/symbol rate, choose decoder, validate sync/CRC/MIC, extract payload offline")
```
