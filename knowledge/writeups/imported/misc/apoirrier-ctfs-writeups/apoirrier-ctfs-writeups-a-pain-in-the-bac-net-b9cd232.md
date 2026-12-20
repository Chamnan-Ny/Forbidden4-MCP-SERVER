# A Pain in the BAC(net)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A29ABAA7F78C4CF0`
> Repository: apoirrier/CTFs-writeups
> Original path: CSAWQual2021/ics/APainInTheBacnet.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/CSAWQual2021/ics/APainInTheBacnet.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CSAWQual 2021
**Difficulty:** 

## Description

Let's open the pcap with Wireshark. We see a number of packets in the BACnet protocol (Building Automation and Control Network). One machine with IP {target_ip} queries several machines to get information, each packet represent one information. Informations are the object name, its state, if it is out-of-service, its value and the unit of this value. The goal is to find a sensor with abnormal values, so we can parse this file, sort sensors by units and take the one that is abnormal.

## Concept

Reproduce the documented solution for A Pain in the BAC(net) and recover the flag.

## Objective

Reproduce the documented solution for A Pain in the BAC(net) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, file, wireshark

## Phases

### exploitation: Solution

I'm using scapy to parse the pcap. Because no extension exists in the contrib scapy library for bacnet, I have parsed myself the packets. In response packets, the property identifier is a 2-byte field and is followed by a 0x3e byte, the actual data, and a 0x3f byte. The following Python code parses the pcap file, then sort all sensors by unit and find the faulty one. Flag:

```python
from scapy.all import *
import struct

machines = []
current = {}

for packet in rdpcap('bacnet.pcap'):
    if packet["IP"].src == "{target_ip}":
        continue
    if bytes(packet)[56:58] == b"\x19\x4d":
        if "name" in current:
            machines.append(current)
        current = {}
        current["name"] = bytes(packet)[62:len(bytes(packet))-1]
    elif bytes(packet)[56:58] == b"\x19\x75":
        current["units"] = bytes(packet)[59:61]
    elif bytes(packet)[56:58] == b"\x19\x55":
        current["value"] = struct.unpack('>f', bytes(packet)[60:64])[0]

lists = {}
for m in machines:
    if "units" not in m:
        continue
    if m["units"] not in lists:
        lists[m["units"]] = []
    lists[m["units"]].append(m)

for x in lists:
    print(lists[x][0]["units"], end=" ")
    all_values = [m["value"] for m in lists[x]]
    print(min(all_values), max(all_values))

print(lists[b"\x91\x13"])
for m in lists[b"\x91\x13"]:
    if m["value"] >= 80000:
        print(m)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `CSAWQual2021/ics/APainInTheBacnet.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/CSAWQual2021/ics/APainInTheBacnet.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
