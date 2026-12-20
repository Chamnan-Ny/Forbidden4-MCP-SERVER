# The Swift Ghost Heist — DNS Tunnel over SWIFT MT103

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A38511312E10A7A6`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/CBE Cyber Month CTF/network/The Swift Ghost Heist — DNS Tunnel over MT103.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/CBE%20Cyber%20Month%20CTF/network/The%20Swift%20Ghost%20Heist%20—%20DNS%20Tunnel%20over%20MT103.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** BunaByte
**Difficulty:** 

## Description

An isolated workstation in an interbank settlement VLAN tunneled an intercepted SWIFT MT103 instruction out over DNS. External DNS is relayed through an internal resolver, and the C2 negotiated a session key during beacon synchronization. Capture: interbank_clearance.pcapng (134 packets)

## Concept

An isolated workstation in an interbank settlement VLAN tunneled an intercepted SWIFT MT103 instruction out over DNS. External DNS is relayed through an internal resolver, and the C2 negotiated a session key during beacon synchronization. Capture: interbank_clearance.pcapng (134 packets)

## Objective

Reproduce the documented solution for The Swift Ghost Heist — DNS Tunnel over SWIFT MT103 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Session key — C2 sync
- 2. Tunnel chunks
- 3. Decrypt
- Decryption Pipeline

## Tools

python, tshark

## Phases

### analysis: 1. Session key — C2 sync

A TXT query/response for c2-sync.session-9941.apex-clearance.net returns: The key is hex-encoded, i.e. 8 bytes:

Documented artifact:
k=e38b417c802f9d61

**Expected:** e3 8b 41 7c 80 2f 9d 61

### analysis: 2. Tunnel chunks

The exfil stream is 28 DNS A queries: Chunks seq00–seq27 are Base32 labels (32 bytes each). Base32-decode each label, sort by sequence number, and concatenate → 559 bytes of ciphertext.

Documented artifact:
.seqNN.apex-clearance.net

### exploitation: 3. Decrypt

The ciphertext is XOR-encrypted with the 8-byte session key repeated: Result: a complete SWIFT MT103 message.

Documented artifact:
plaintext = ciphertext XOR key[i mod 8]

### exploitation: Decryption Pipeline

Extract the DNS query names with tshark and reconstruct the tunnel payload using the XOR key derived from the ICMP handshake:

```bash
tshark -r interbank_clearance.pcapng -Y 'dns.qry.type == 1 && dns.flags.response == 0' -T fields -e dns.qry.name | \
  grep "apex-clearance.net" | sort -u | python3 -c '
import sys, base64

key = bytes.fromhex("e38b417c802f9d61")
chunks = []
for line in sys.stdin:
    parts = line.strip().split(".")
    if len(parts) >= 3 and parts[1].startswith("seq"):
        seq = int(parts[1][3:])
        lbl = parts[0].upper()
        lbl += "=" * ((8 - len(lbl) % 8) % 8)
        chunks.append((seq, base64.b32decode(lbl)))

chunks.sort()
ct = b"".join(c[1] for c in chunks)
print(bytes(b ^ key[i % len(key)] for i, b in enumerate(ct)).decode(errors="replace"))
'
```

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/CBE Cyber Month CTF/network/The Swift Ghost Heist — DNS Tunnel over MT103.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/CBE%20Cyber%20Month%20CTF/network/The%20Swift%20Ghost%20Heist%20—%20DNS%20Tunnel%20over%20MT103.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
