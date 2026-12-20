# Bussing Around

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B583AE17F19763B`
> Repository: JoeLipinski/CTF-Writeups
> Original path: markdown/Huntress '25/Day 18/Bussing Around.md
> Source: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Huntress%20'25/Day%2018/Bussing%20Around.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Introduction 2. Setup 3. Reconnaissance 4. Enumeration 5. Exploitation 6. Post-Exploitation/Flag 7. Lessons Learned 8. References

## Concept

First, we need to understand what's in the PCAP file and identify the communication patterns. Findings: Single TCP Stream: {target_ip}:55995 {target_ip}:502 Port 502: Standard Modbus/TCP port 16,906 total frames with approximately 1.2 MB of data Traffic duration: ~2.16 seconds

## Objective

Reproduce the documented solution for Bussing Around and recover the flag.

## Prerequisites

- Operating System: macOS (any Linux distribution with TShark works) Tools Used: TShark (Wireshark CLI tool) Python3 Standard Unix utilities (unzip, cat) Files Provided: bussing_around.pcapng

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction
- Initial PCAP Analysis
- Modbus Traffic Overview
- Identifying Modbus Unit IDs

## Tools

python, file, wireshark, tshark

## Phases

### analysis: Introduction

Objective: Extract a hidden flag from Modbus/TCP traffic captured in a PCAP file from an Industrial Control System (ICS) environment. Description: An engineer noticed that an HMI (Human-Machine Interface) was behaving abnormally and captured network traffic. The traffic appears to be gibberish, but some of it originates from someone's computer rather than legitimate PLC traffic. Our goal is to analyze the Modbus protocol communications and extract the hidden data. Challenge Prompt: Flag Format:

Documented artifact:
One of the engineers noticed that an HMI was going haywire.

He took a packet capture of some of the traffic but he can't make any sense of it... 
it just looks like gibberish!

For some reason, some of the traffic seems to be coming from someone's computer. 
Can you help us figure out what's going on?

### analysis: Initial PCAP Analysis

First, we need to understand what's in the PCAP file and identify the communication patterns. Findings: Single TCP Stream: {target_ip}:55995 {target_ip}:502 Port 502: Standard Modbus/TCP port 16,906 total frames with approximately 1.2 MB of data Traffic duration: ~2.16 seconds

```bash
# Check basic statistics about the capture
tshark -r bussing_around.pcapng -q -z io,phs

# View TCP conversations
tshark -r bussing_around.pcapng -q -z conv,tcp
```

### analysis: Modbus Traffic Overview

Key Observations: Modbus Function Code 6: Write Single Register Modbus Function Code 5: Write Single Coil Traffic is from {target_ip} (attacker's computer) to {target_ip} (PLC/HMI) Multiple Unit IDs in use: 3, 6, 12, 38

```bash
# View sample Modbus packets
tshark -r bussing_around.pcapng -Y "modbus" | head -20
```

### analysis: Identifying Modbus Unit IDs

Different Modbus unit IDs may contain different parts of the hidden data. Results: Unit 3: 2,240 packets (Function Code 6 - Write Register) Unit 6: 2,274 packets (Function Code 6 - Write Register) Unit 12: 2,224 packets (Function Code 5 - Write Coil) Unit 38: 4,528 packets (Function Code 6 - Write Register) ⚠️ Twice as many!

```bash
# Count packets by unit ID
tshark -r bussing_around.pcapng -Y "modbus" -T fields -e mbtcp.unit_id | sort | uniq -c
```

### analysis: Unit 38 - The Suspicious Unit

Unit 38 has exactly twice as many packets as the others, suggesting data duplication. Discovery: Values are either 0 or 1, and each value appears twice consecutively! This is a bitstream where each bit is duplicated.

```bash
# Extract register values from Unit 38
tshark -r bussing_around.pcapng -Y "modbus.func_code == 6 && mbtcp.unit_id == 38" \
  -T fields -e modbus.regval_uint16 | head -20
```

**Expected:** 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1...

### analysis: Unit 3 - Base64-like Data

Discovery: Values like 63, 79, 64, 43, 66, 78 appear twice. When converted to ASCII: 63 = '?', 79 = 'O', 64 = '@', 43 = '+', 66 = 'B', 78 = 'N' Pattern: ?O@+BNO... resembles Base64 encoding

```bash
# Extract register values from Unit 3
tshark -r bussing_around.pcapng -Y "modbus.func_code == 6 && mbtcp.unit_id == 3" \
  -T fields -e modbus.regval_uint16 | head -20
```

### analysis: Method 1: Analyzing Unit 3 (Dead End)

Initially attempted to decode Unit 3 as Base64: Result: Binary data, but no flag found. This was a decoy or additional layer.

```bash
tshark -r bussing_around.pcapng -Y "modbus.func_code == 6 && mbtcp.unit_id == 3" \
  -T fields -e modbus.regval_uint16 | python3 -c "
import sys
import base64
values = [int(line.strip()) for line in sys.stdin if line.strip()]
# Take every other value (skip duplicates)
unique_vals = values[::2]
data = ''.join(chr(v) for v in unique_vals)
decoded = base64.b64decode(data)
print(decoded.decode('latin-1'))
"
```

### exfiltration: Step 1: Extract the Bitstream

Output: Saved 283 bytes to extracted.zip

```bash
tshark -r bussing_around.pcapng \
  -Y "modbus.func_code == 6 && mbtcp.unit_id == 38" \
  -T fields -e modbus.regval_uint16 | python3 -c "
import sys
values = [int(line.strip()) for line in sys.stdin if line.strip()]
# Take every other value to remove duplicates
unique_vals = values[::2]
bit_string = ''.join(str(v) for v in unique_vals)
# Convert bits to bytes
byte_data = bytearray()
for i in range(0, len(bit_string) - 7, 8):
    byte = bit_string[i:i+8]
    byte_data.append(int(byte, 2))
# Save to file
with open('extracted.zip', 'wb') as f:
    f.write(byte_data)
print('Saved', len(byte_data), 'bytes to extracted.zip')
"
```

**Expected:** Output: Saved 283 bytes to extracted.

### analysis: Step 2: Verify ZIP File

Result: extracted.zip: Zip archive data, at least v1.0 to extract

```bash
# Check if it's a valid ZIP file
file extracted.zip
```

### analysis: Step 3: Examine ZIP Contents

Discovery: Contains flag.txt ZIP comment reveals password: The password is <REDACTED_HASH>

```bash
# List contents without extracting
unzip -l extracted.zip
```

### exfiltration: Step 4: Extract with Password

Success! File flag.txt extracted.

```bash
unzip -P 5939f3ec9d820f23df20948af09a5682 extracted.zip
```

### flag_recovery: Capturing the Flag

[!success] Flag <REDACTED_FLAG>

```bash
cat flag.txt
```

## Source

- Repository: `JoeLipinski/CTF-Writeups`
- Path: `markdown/Huntress '25/Day 18/Bussing Around.md`
- Commit: `5252d88d73c4d69499573bae113eeee6ccca2699`
- URL: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Huntress%20'25/Day%2018/Bussing%20Around.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
