# Anesthesia Gateway -- Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D443E65B00AA4855`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: IoT/Anesthesia_Gateway/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Anesthesia_Gateway/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

MQTT broker simulating an anesthesia monitoring gateway. A debug topic leaks an encoded firmware blob. Reverse the encoding to extract a maintenance key and publish it to unlock the flag.

## Concept

MQTT broker simulating an anesthesia monitoring gateway. A debug topic leaks an encoded firmware blob. Reverse the encoding to extract a maintenance key and publish it to unlock the flag.

## Objective

Reproduce the documented solution for Anesthesia Gateway -- Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Connect and discover topics
- 3. Decode the blob
- 4. Extract maintenance key
- 5. Publish key and get flag

## Tools

python

## Phases

### recon: 1. Connect and discover topics

Topics discovered: sainte-mika/or13/vitals -- patient vital signs (JSON) sainte-mika/or13/sevoflurane -- anesthetic gas data sainte-mika/or13/propofol -- infusion pump data sainte-mika/or13/ventilator -- mechanical ventilator data sainte-mika/or13/alarms -- alarm status (note: "network": "WIRED-MED") sainte-mika/or13/debug/firmware -- base64-encoded blob (every 45s)

```bash
mosquitto_sub -h HOST -t "sainte-mika/#" -v
```

### exploitation: 3. Decode the blob

The encoding chain is: JSON -> zlib -> XOR("WIRED") -> base64 To reverse:

```python
import base64, zlib

blob = ""
raw = base64.b64decode(blob)

# XOR with key "WIRED" (hint: WIRED-MED appears in alarm data)
key = b"WIRED"
xored = bytes(b ^ key[i % len(key)] for i, b in enumerate(raw))

# After XOR, bytes start with 78 9C (zlib magic)
config = zlib.decompress(xored)
print(config.decode())
```

### exfiltration: 4. Extract maintenance key

The decoded JSON contains:

Documented artifact:
{
    "maintenance_key": "N4V1-C4R3-0R13-L41N"
}

### flag_recovery: 5. Publish key and get flag

Subscribe to the flag topic:

```bash
mosquitto_pub -h HOST -t "sainte-mika/or13/maintenance/unlock" -m "N4V1-C4R3-0R13-L41N"
```

### flag_recovery: 5. Publish key and get flag (command 2)

Subscribe to the flag topic:

```bash
mosquitto_sub -h HOST -t "sainte-mika/or13/maintenance/flag"
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `IoT/Anesthesia_Gateway/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Anesthesia_Gateway/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
