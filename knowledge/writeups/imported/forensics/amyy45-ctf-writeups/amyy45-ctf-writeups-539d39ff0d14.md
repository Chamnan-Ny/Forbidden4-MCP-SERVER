# panthom intruder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F64BC1C30C31FA37`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Forensics/panthom_intruder.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/panthom_intruder.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF 2025
**Difficulty:** 

## Description

Challenge Name: Ph4nt0m 1ntrud3r Category: Forensics Difficulty: Easy Platform: picoCTF 2025 Author: PRINCE NIYONSHUTI N. Date: 24-02-26

## Concept

Reproduce the documented solution for panthom intruder and recover the flag.

## Objective

Reproduce the documented solution for panthom intruder and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/5 snippets parsed; none executed.

## Indicators

- 3.1 Download and Inspect the PCAP
- 3.2 Extract Packet Details
- 3.3 Decode Payloads with Python
- 3.4 Decode Hex → Base64 → ASCII

## Tools

wget, python, strings, file, wireshark, tshark, dig

## Phases

### analysis: 3.1 Download and Inspect the PCAP

Output shows only 22 packets, all TCP, captured over ~6ms.

```bash
wget  -O myNetworkTraffic.pcap
capinfos myNetworkTraffic.pcap
```

**Expected:** Output shows only 22 packets, all TCP, captured over ~6ms.

### exfiltration: 3.2 Extract Packet Details

Each packet has a hex payload — but strings and grep picoCTF find nothing directly.

```bash
tshark -r myNetworkTraffic.pcap -T fields -e frame.number -e frame.time_delta -e tcp.payload 2>/dev/null
```

### exploitation: 3.3 Decode Payloads with Python

Each payload is a hex string that decodes to an ASCII Base64 string.

```python
import dpkt

with open('myNetworkTraffic.pcap', 'rb') as f:
    pcap = dpkt.pcap.Reader(f)
    for i, (ts, buf) in enumerate(pcap):
        ip = dpkt.ip.IP(buf)
        tcp = ip.tcp
        print(f"Pkt {i+1}: payload={tcp.data.hex()}")
```

### exploitation: 3.4 Decode Hex → Base64 → ASCII

Output shows flag fragments scattered across packets:

```python
import dpkt
import base64

with open('myNetworkTraffic.pcap', 'rb') as f:
    pcap = dpkt.pcap.Reader(f)
    for i, (ts, buf) in enumerate(pcap):
        ip = dpkt.ip.IP(buf)
        tcp = ip.tcp
        ascii_str = tcp.data.decode('ascii')        # hex bytes → ASCII Base64
        decoded = base64.b64decode(ascii_str).decode('ascii', errors='replace')
        print(f"Pkt {i+1}: {decoded}")
```

### exploitation: 3.4 Decode Hex → Base64 → ASCII (command 2)

Output shows flag fragments scattered across packets:

Documented artifact:
Pkt 3:  bh_4r_a
Pkt 5:  nt_th4t
Pkt 7:  picoCTF
Pkt 14: _34sy_t
Pkt 16: }
Pkt 22: {1t_w4s

### flag_recovery: 3.5 Sort by Timestamp to Assemble Flag

Output:

```python
import dpkt
import base64

with open('myNetworkTraffic.pcap', 'rb') as f:
    pcap = dpkt.pcap.Reader(f)
    packets = []
    for ts, buf in pcap:
        try:
            ip = dpkt.ip.IP(buf)
            tcp = ip.tcp
            ascii_str = tcp.data.decode('ascii')
            decoded = base64.b64decode(ascii_str).decode('ascii', errors='replace')
            packets.append((ts, decoded))
        except:
            pass

# Sort by timestamp
packets.sort(key=lambda x: x[0])

# Filter only fully printable fragments
flag_parts = [p[1] for p in packets if all(32 <= ord(c) <= 126 for c in p[1])]
print(''.join(flag_parts))
```

### flag_recovery: 3.5 Sort by Timestamp to Assemble Flag (command 2)

Output:

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Forensics/panthom_intruder.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/panthom_intruder.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
