# CTF Forensics - Network - ICMP Echo Payload Length as Covert Channel (TokyoWesterns CTF 4th 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-33F72F1F717F2435`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/network.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/network.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network`
**Platform:** Network forensics
**Difficulty:** medium

## Description

A PCAP contains a sequence of ICMP echo-request packets. The payload bytes look random, but the *length* of each payload is a printable ASCII character — the sender uses ping -s per character to smuggle the flag past any content-level IDS. Content inspection reveals nothing; only the per-packet length field carries the data.

## Concept

A PCAP contains a sequence of ICMP echo-request packets. The payload bytes look random, but the *length* of each payload is a printable ASCII character — the sender uses ping -s per character to smuggle the flag past any content-level IDS. Content inspection reveals nothing; only the per-packet length field carries the data.

## Objective

Apply the documented DNS Exfiltration Oracle via Binary Response Probing (ASIS CTF Finals 2017) technique when a challenge shows the same pattern.

## Prerequisites

- Wireshark/tshark
- Keylog or private key
- Optional: gdb/strings for coredump

## Validation Notes

Extracted from a public source document. Not independently executed in this environment.

## Indicators

- pcap with TLS handshake
- SSLKEYLOGFILE or sslkeys.log artifact
- Server private key supplied
- Weak RSA certificate modulus
- Command-line packet capture tool for quick network forensics triage.
- tcpdump Quick Reference
- To decrypt TLS traffic in Wireshark, provide either the pre-master secret or a keylog file.
- TLS/SSL Decryption via Keylog File
- Step 1: TCP conversations Step 2: Established connections (SYN-ACK) Step 3: Follow TCP stream Reverse shell indicators: bash: cannot set terminal process group bash: no job control
- Post-Exploitation Traffic
- Step 1: Extract NTLMv2 hash Step 2: Crack with hashcat Step 3: Derive SMB 3.1.1 session keys (Python) Step 4: Decrypt (AES-128-GCM)
- SMB3 Encrypted Traffic
- (Gibberish): USB keyboard PCAP with simultaneous multi-key presses = stenography chording.
- USB HID Stenography/Chord PCAP (UTCTF 2024)
- (1.5x-engineer): "1.5x" hints at the encoding ratio.
- BCD Encoding in UDP (VuwCTF 2025)
- (Dead Drop): Small PCAP with TCP streams containing HTTP traffic. Exfiltrated data uploaded as a file via multipart form POST.
- HTTP File Upload Exfiltration in PCAP (MetaCTF 2026)
- Given a PCAP with HTTPS traffic and a coredump from the server/client process, extract the TLS master key from OpenSSL's in-memory session structure to decrypt the traffic.
- TLS Master Key Extraction from Coredump (PlaidCTF 2014)
- PCAP contains multiple HTTP file transfers with MD5-hash filenames, all the same size except one smaller file. Files are fragments of a split archive (e.g., 7z) that must be reasse
- Split Archive Reassembly from HTTP Transfers (ASIS CTF Finals 2013)
- Captured WiFi traffic in pcapng format can be decrypted if the WEP/WPA key is recovered through brute force or is known.
- WPA/WEP WiFi Decryption from PCAP (DefCamp CTF 2016)
- Corrupted packet capture files can be repaired to make them openable in Wireshark.
- Corrupted PCAP Repair with pcapfix (CSAW CTF 2016)
- SAP Dialog frames in network captures can be decrypted using Cain and Abel on Windows.
- SAP Dialog Protocol Decryption from PCAP (GreHack CTF 2016)
- DNS queries to subdomains with binary string prefixes act as an oracle: the server returns NOERROR when the prefix matches the flag bits, NXDOMAIN otherwise. Build the binary strin
- DNS Exfiltration Oracle via Binary Response Probing (ASIS CTF Finals 2017)
- A PCAP contains a sequence of ICMP echo-request packets. The payload bytes look random, but the *length* of each payload is a printable ASCII character — the sender uses ping -s pe
- ICMP Echo Payload Length as Covert Channel (TokyoWesterns CTF 4th 2018)

## Tools

tshark, Wireshark, openssl, rsatool, strings, file, wireshark, tcpdump, curl, python, hashcat, volatility

## Phases

### analysis: Recognize ICMP Echo Payload Length as Covert Channel (TokyoWesterns CTF 4th 2018)

A PCAP contains a sequence of ICMP echo-request packets. The payload bytes look random, but the *length* of each payload is a printable ASCII character — the sender uses ping -s per character to smuggle the flag past any content-level IDS. Content inspection reveals nothing; only the per-packet length field carries the data.

### exploitation: ICMP Echo Payload Length as Covert Channel (TokyoWesterns CTF 4th 2018)

Apply the documented icmp echo payload length as covert channel (tokyowesterns ctf 4th 2018) technique with challenge-specific parameters and inspect the result.

```python
from scapy.all import rdpcap, ICMP

pkts = rdpcap('capture.pcap')
flag = ''.join(
    chr(len(p[ICMP].payload))
    for p in pkts
    if ICMP in p and p[ICMP].type == 8   # echo-request
)
print(flag)
```

## Lessons Learned

- Keylog files are the simplest path.
- TLS 1.3 requires the per-session secret, not the server private key.

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/network.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/network.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#tcpdump-quick-reference
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#tlsssl-decryption-via-keylog-file
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#post-exploitation-traffic
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#smb3-encrypted-traffic
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#usb-hid-stenographychord-pcap-utctf-2024
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#bcd-encoding-in-udp-vuwctf-2025
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#http-file-upload-exfiltration-in-pcap-metactf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#tls-master-key-extraction-from-coredump-plaidctf-2014
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#split-archive-reassembly-from-http-transfers-asis-ctf-finals-2013
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#wpawep-wifi-decryption-from-pcap-defcamp-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#corrupted-pcap-repair-with-pcapfix-csaw-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#sap-dialog-protocol-decryption-from-pcap-grehack-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#dns-exfiltration-oracle-via-binary-response-probing-asis-ctf-finals-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network.md#icmp-echo-payload-length-as-covert-channel-tokyowesterns-ctf-4th-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
