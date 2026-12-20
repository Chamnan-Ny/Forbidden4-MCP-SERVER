# Telegraph Intercept — IMTP Wire Reassembly

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A2B15A7A2EF809AD`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: ADWA CTF/forensics/Telegraph Intercept — IMTP Wire Reassembly.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/forensics/Telegraph%20Intercept%20—%20IMTP%20Wire%20Reassembly.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** ADWA CTF
**Difficulty:** 

## Description

We are given a network capture (intercept.pcap, ~30 KB) recorded from a tapped copper telegraph line on the eve of the Battle of Adwa. The traffic contains command and control chatter, relay heartbeats, position reports, and encrypted telegraph wires sent across the line. The objective is to isolate General Baratieri's encoded dispatches, determine the cipher key, and reassemble the fragments into the royal token.

## Concept

We are given a network capture (intercept.pcap, ~30 KB) recorded from a tapped copper telegraph line on the eve of the Battle of Adwa. The traffic contains command and control chatter, relay heartbeats, position reports, and encrypted telegraph wires sent across the line. The objective is to isolate General Baratieri's encoded dispatches, determine the cipher key, and reassemble the fragments into the royal token.

## Objective

Reproduce the documented solution for Telegraph Intercept — IMTP Wire Reassembly and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Protocol Identification
- 2. Discovering the Cipher Key
- Solution

## Tools

python, tshark

## Phases

### analysis: 1. Protocol Identification

Inspecting the packet capture with tshark: The capture features custom protocol traffic labeled IMTP/1.0 (Italian Military Telegraph Protocol) running over TCP ports 1896 and 5000, along with background SMTP and HTTP telemetry: {target_ip}: Baratieri Forward HQ (BARATIERI_FWD) {target_ip}: Sauria Relay Switchboard (SAURIA_RELAY) {target_ip}: Massawa Coastal Station (MASSAWA) {target_ip}: Regional Cipher Bureau

```bash
tshark -r intercept.pcap -T fields -e tcp.stream -e _ws.col.Protocol -e _ws.col.Info | head -n 25
```

### recon: 2. Discovering the Cipher Key

Looking for system configuration messages, TCP Stream 16 reveals a key rotation directive from the Cipher Bureau to the Sauria Relay: The active cryptographic key is identified as:

**Expected:** IMTP/1.0 SYSTEM_KEY_ROTATION UNIT=CIPHER_BUREAU KEY_ID=ADWA EPOCH=18960229
IMTP/1.0 SYSTEM_ACK KEY_ROTATION_CONFIRMED
...
KEY = b"ADWA"

### exploitation: Solution

Decoding the Base64 payloads and decrypting them with repeating XOR against key ADWA:

```python
import base64

def xor_decrypt(data: bytes, key: bytes) -> bytes:
    return bytes([b ^ key[i % len(key)] for i, b in enumerate(data)])

key = b"ADWA"

wires = {
    "A": "AgsZBwgAEg8VDRYNYRASDQQDBQARDHcFCBcHABUHH3tLAgUODH53Ag4JGggSFxYTCAt3AggSHg0EZBEEEwAeDwAKEw5hCRYTFQ0ZCEsQGHthAxIPBBYWDQRkGBMEFwMEYQYWEwAQHgQTDV0OEQEFABUNAQQeDRN7YXI2ciR8M3BwIWElIidlJHR1MXUkfGd3J04REwADGgQPEG1hcGtkSwMLExh7ZBYlNiUUFQc/IyQtITAzIE4=",
    "B": "AgsZBwgAEg8VDRYNYRASDQQDBQARDHcFCBcHABUHH3tLAgUODH53Ag4JGggSFxYTCAt3AggSHg0EZBEEEwAeDwAKEw5hCRYTFQ0ZCEsQGHthAxIPBBYWDQRkGBMEFwMEYQYWEwAQHgQTDV0HEwUQDAQKA3thdnhySwYYBRh+dzEpaT4vNSElIiQ0Ix5ycF0=",
    "C": "AgsZBwgAEg8VDRYNYRASDQQDBQARDHcFCBcHABUHH3tLAgUODH53Ag4JGggSFxYTCAt3AggSHg0EZBEEEwAeDwAKEw5hCRYTFQ0ZCEsQGHthAxIPBBYWDQRkGBMEFwMEYQYWEwAQHgQTDV0HEwUQDAQKA3thd3hySwYYBRh+d3gndGdzcnI2eSUhNnIkOV0AFBAfe2EAGB4PCwMeBAoQAAYBCBYIEB8OFBAIAg4KBA4NDRMAFQ0YD0s="
}

fragments = {}
for wire_id, b64_payload in wires.items():
    raw_cipher = base64.b64decode(b64_payload)
    decrypted = xor_decrypt(raw_cipher, key).decode("latin1")
    print(f"=== WIRE {wire_id} ===")
    print(decrypted)
```

## Lessons Learned

- Network captures often interleave decoy data and chatter with mission-critical traffic; filtering by sequence IDs or wire numbers isolates genuine payloads.
- Control-plane protocol traffic (such as key exchanges or rotation announcements) can directly reveal cryptographic keys for data-plane dispatches.
- Segmented messages across multiple TCP streams require systematic ordering using metadata headers (e.g., FRAGMENT: X/Y).

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `ADWA CTF/forensics/Telegraph Intercept — IMTP Wire Reassembly.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/forensics/Telegraph%20Intercept%20—%20IMTP%20Wire%20Reassembly.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
