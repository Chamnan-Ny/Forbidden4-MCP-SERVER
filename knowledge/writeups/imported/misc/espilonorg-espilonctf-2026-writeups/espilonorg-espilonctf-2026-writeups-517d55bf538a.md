# Anesthesia Gateway

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69FAE1F51B720595`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: IoT/Anesthesia_Gateway/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Anesthesia_Gateway/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** medium

## Description

The anesthesia monitoring gateway in Operating Room 13 at Clinique Sainte-Mika is broadcasting live data over MQTT. Something unusual is being transmitted on the network. The contractor left a debug channel open. Connect to the MQTT broker and investigate. MQTT Broker: tcp/:1883 Format: <REDACTED_FLAG>

## Concept

The anesthesia monitoring gateway in Operating Room 13 at Clinique Sainte-Mika is broadcasting live data over MQTT. Something unusual is being transmitted on the network. The contractor left a debug channel open. Connect to the MQTT broker and investigate. MQTT Broker: tcp/:1883 Format: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Anesthesia Gateway and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Connect and discover topics
- Step 3 — Reverse the encoding chain
- Step 4 — Extract the maintenance key
- Step 5 — Publish the key and get the flag

## Tools

python, git

## Phases

### recon: Step 1 — Connect and discover topics

Topics discovered:

```bash
mosquitto_sub -h  -t "sainte-mika/#" -v
```

### analysis: Step 3 — Reverse the encoding chain

The chain is: base64 → XOR("WIRED") → zlib → JSON

```python
import base64, zlib, json

blob = ""

# Step 1: base64 decode
raw = base64.b64decode(blob)

# Step 2: XOR with key "WIRED"
key = b"WIRED"
xored = bytes(b ^ key[i % len(key)] for i, b in enumerate(raw))

# Verify: first two bytes after XOR should be 0x78 0x9C (zlib magic)
assert xored[:2] == b'\x78\x9C', "Key is wrong — magic bytes don't match"

# Step 3: zlib decompress
decompressed = zlib.decompress(xored)

# Step 4: parse JSON
config = json.loads(decompressed.decode())
print(config)
```

### exfiltration: Step 4 — Extract the maintenance key

The decoded JSON contains: The key is a leetspeak encoding of "Navi Care OR13 Lain".

Documented artifact:
{
    "maintenance_key": "N4V1-C4R3-0R13-L41N"
}

### flag_recovery: Step 5 — Publish the key and get the flag

Subscribe to the flag topic:

```bash
mosquitto_pub -h  -t "sainte-mika/or13/maintenance/unlock" -m "N4V1-C4R3-0R13-L41N"
```

### flag_recovery: Step 5 — Publish the key and get the flag (command 2)

Subscribe to the flag topic:

```bash
mosquitto_sub -h  -t "sainte-mika/or13/maintenance/flag"
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `IoT/Anesthesia_Gateway/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Anesthesia_Gateway/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
