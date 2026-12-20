# BTLE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82C8CD8913DCBA42`
> Repository: apoirrier/CTFs-writeups
> Original path: PBCTF2021/Misc/BTLE.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PBCTF2021/Misc/BTLE.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** PBCTF 2021
**Difficulty:** 

## Description

By looking at the pcap file in Wireshark we see that it is Bluetooth communication. A lot of packets don't have relevant data in them. Relevant data are in packets who have the Bluetooth Attribute Protocol. We can filter them with the filter btatt. We see a packet with a flag, but sadly it is redacted as specified in the challenge description. However we see a lot of packets which write data on the server, such as this one: Data is written at some specific offset. So we can retrieve the flag!

## Concept

Reproduce the documented solution for BTLE and recover the flag.

## Objective

Reproduce the documented solution for BTLE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, file, wireshark

## Phases

### exploitation: Solution

I'm using Scapy to read the PCAP and extract the data. Flag:

```python
from scapy.all import *

current = []
for packet in rdpcap('btle.pcap'):
    if "Prepare Write Response" in packet:       
        offset = packet["Prepare Write Response"].offset
        data = bytes(packet["Prepare Write Response"].data)
        if offset + len(data) > len(current):
            current = current + ([0] * (offset + len(data) - len(current)))
        for i in range(offset, offset + len(data)):
            current[i] = data[i - offset]
print(current)
print("".join([chr(x) for x in current]))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `PBCTF2021/Misc/BTLE.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PBCTF2021/Misc/BTLE.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
