# solve chimera

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-615880BCE00BA67D`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: network/Operation Chimera/solve/solve_chimera.py
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/network/Operation%20Chimera/solve/solve_chimera.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

!/usr/bin/env python3 Operation Chimera solver: pcap -> decrypted ELF -> flag usage: python3 solve_chimera.py operation_chimera.pcap ServerHello.random from the fake TLS handshake with delta.corp.internal ({target_ip}) 1. pull the UDP payloads of the tunnel queries

## Concept

!/usr/bin/env python3 Operation Chimera solver: pcap -> decrypted ELF -> flag usage: python3 solve_chimera.py operation_chimera.pcap ServerHello.random from the fake TLS handshake with delta.corp.internal ({target_ip}) 1. pull the UDP payloads of the tunnel queries

## Objective

Use the documented solve chimera script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve chimera
- forensics
- Python

## Tools

python, tshark

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 Operation Chimera solver: pcap -> decrypted ELF -> flag usage: python3 solve_chimera.py operation_chimera.pcap ServerHello.random from the fake TLS handshake with delta.corp.internal ({target_ip}) 1. pull the UDP payloads of the tunnel queries

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve chimera

Run the documented solve chimera script with challenge-specific values.

```python
#!/usr/bin/env python3
# Operation Chimera solver: pcap -> decrypted ELF -> flag
# usage: python3 solve_chimera.py operation_chimera.pcap
import hashlib, hmac, subprocess, sys

PCAP = sys.argv[1]
# ServerHello.random from the fake TLS handshake with delta.corp.internal ({target_ip})
KEY = bytes.fromhex("3c891e45aad02f81b7649e125088da7c913247f008c3296b8a714e5d2319bb04")

def crc16_ccitt_false(data):
    crc = 0xFFFF
    for b in data:
        crc ^= b  exfil.bin")

# 2. invert the flag checker at 0x1580
sbox, tgt = elf[0x6280:0x6380], elf[0x6240:0x6240 + 43]
inv = {v: i for i, v in enumerate(sbox)}
state, prev, add, flag = 0xA5, 0x5C, 13, bytearray()
for i in range(43):
    state = ((state > 3) | (x << 5)) & 0xFF           # undo rol 3
    flag.append(inv[(t - add) & 0xFF] ^ state)
    prev, add = tgt[i], add + 7
print("[+] flag:", flag.decode())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `network/Operation Chimera/solve/solve_chimera.py`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/network/Operation%20Chimera/solve/solve_chimera.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
