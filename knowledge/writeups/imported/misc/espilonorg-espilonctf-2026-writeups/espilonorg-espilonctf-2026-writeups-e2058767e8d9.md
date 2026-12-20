# Observe The Wired

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1AC6F95C1CA92F8F`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: IoT/Observe_The_Wired/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Observe_The_Wired/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** medium

## Description

An IoT module from Clinique Sainte-Mika (Room 013) communicates via CoAP on the WIRED-MED network. The stream seems stable... but the observation layer hides a key fragment. In The Wired, only observers hear the truth.* Explore the CoAP resources, observe the stream, reconstruct the key, decode the firmware blob, and open the maintenance channel. CoAP: udp/:5683 Format: <REDACTED_FLAG>

## Concept

An IoT module from Clinique Sainte-Mika (Room 013) communicates via CoAP on the WIRED-MED network. The stream seems stable... but the observation layer hides a key fragment. In The Wired, only observers hear the truth.* Explore the CoAP resources, observe the stream, reconstruct the key, decode the firmware blob, and open the maintenance channel. CoAP: udp/:5683 Format: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Observe The Wired and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Discover resources
- Step 1 — Discover resources (command 2)
- Step 2 — Get fragment A
- Step 3 — Get fragment B

## Tools

python, git

## Phases

### exploitation: Step 1 — Discover resources

Returns a comma-separated list of resource links (RFC 6690 format):

```bash
coap-client -m get coap:///.well-known/core
```

### exploitation: Step 1 — Discover resources (command 2)

Returns a comma-separated list of resource links (RFC 6690 format):

Documented artifact:
,,,
;obs,,

### analysis: Step 2 — Get fragment A

Response includes: fragment_a: WIRED

```bash
coap-client -m get coap:///status
```

### analysis: Step 3 — Get fragment B

Response includes: fragment_b: LAIN

```bash
coap-client -m get coap:///telemetry/heart
```

### analysis: Step 4 — Observe the stream for fragment C

Subscribe to the observable resource for 30 seconds: Among the periodic notifications, one JSON payload contains:

```bash
coap-client -m get -s 30 -o observe_out.txt coap:///wired/stream
```

**Expected:** {"fragment_c": "23", "node": "013"}

### analysis: Step 5 — Build the XOR key

Concatenate fragments in order A + B + C:

Documented artifact:
WIRED + LAIN + 23 = WIREDLAIN23

### exploitation: Step 6 — Download and decode the firmware blob

The response is a text payload with base64 between markers: Save and decode:

```bash
coap-client -m get coap:///archive/firmware
```

### exploitation: Step 6 — Download and decode the firmware blob (command 2)

The response is a text payload with base64 between markers: Save and decode:

Documented artifact:
FIRMWARE_B64_BEGIN

FIRMWARE_B64_END

### exploitation: Step 6 — Download and decode the firmware blob (command 3)

The response is a text payload with base64 between markers: Save and decode:

```python
import base64, json

with open("firmware.b64") as f:
    b64_data = f.read().strip()

raw = base64.b64decode(b64_data)

# XOR with key WIREDLAIN23
key = b"WIREDLAIN23"
decoded = bytes(b ^ key[i % len(key)] for i, b in enumerate(raw))

config = json.loads(decoded.decode())
print(config["maintenance_key"])
# 0BS3RV3-L41N-23
```

### flag_recovery: Step 7 — Unlock and get the flag

The response contains the flag.

```bash
coap-client -m post -e "0BS3RV3-L41N-23" coap:///maintenance/unlock
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `IoT/Observe_The_Wired/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Observe_The_Wired/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
