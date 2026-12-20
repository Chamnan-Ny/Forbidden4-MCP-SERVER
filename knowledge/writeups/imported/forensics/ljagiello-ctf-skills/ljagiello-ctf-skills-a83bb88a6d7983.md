# CTF Forensics - Network (Advanced) - ICMP Ping Time-Delay Covert Channel (DefCamp 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-167E16C73BBCA5F4`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/network-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#packet-interval-timing-based-encoding-ehax-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Strange PDF): A PDF contains objects not referenced by the page tree. To reveal hidden content: (1) examine raw PDF objects with qpdf --show-xref or a text editor, (2) identify unreferenced content stream objects, (3) modify the /Kids array in the Pages object to include hidden page references, (4) increment the /Count value, (5) re-render the PDF to display previously hidden pages containing flag data.

## Concept

(Strange PDF): A PDF contains objects not referenced by the page tree. To reveal hidden content: (1) examine raw PDF objects with qpdf --show-xref or a text editor, (2) identify unreferenced content stream objects, (3) modify the /Kids array in the Pages object to include hidden page references, (4) increment the /Count value, (5) re-render the PDF to display previously hidden pages containing flag data.

## Objective

Apply the documented Packet Reconstruction via Checksum Validation (Break In 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- (Breathing Void): Large PCAPNG with millions of packets, but only a few hundred on one interface carry data. The signal is in the timing gaps between identical packets, not their c
- Packet Interval Timing-Based Encoding (EHAX 2026)
- ($whoami): SMB2 authentication in packet capture.
- NTLMv2 Hash Cracking from PCAP (Pragyan 2026)
- (pCapsized): Suspicious TCP packets with chaotic flag combinations (FIN+SYN, SYN+RST+PSH+URG, etc.). The 6 TCP flag bits encode base64 characters.
- TCP Flag Covert Channel (BearCatCTF 2026)
- (Last Byte Standing): PCAP with DNS queries where data is encoded in the last byte of each query name.
- DNS Query Name Last-Byte Steganography (UTCTF 2026)
- (Half Awake): PCAP with multiple protocol layers hiding data. Requires protocol-aware extraction, XOR decryption with a key found in-band, and merging parallel data streams.
- Multi-Layer PCAP with XOR + ZIP (UTCTF 2026)
- (Cursed Map): HTTP download of a file that decompresses to gigabytes (decompression bomb). The flag is sandwiched between two bomb halves at a seam in the compressed data.
- Brotli Decompression Bomb Seam Analysis (BearCatCTF 2026)
- (UntilTime): PCAP with SMB2 authentication followed by RPC calls over \pipe\lsarpc. The attacker enumerates Active Directory accounts by iterating RIDs (Relative Identifiers) throu
- SMB RID Recycling via LSARPC (Midnight 2026)
- (UntilTime): After enumerating valid machine account RIDs via RID recycling, the attacker sends NTP requests with those RIDs to extract HMAC-MD5 authentication material from the do
- Timeroasting / MS-SNTP Hash Extraction (Midnight 2026)
- Data hidden in ICMP echo request/reply payloads with byte-level rotation encoding:
- ICMP Payload Steganography with Byte Rotation (HackIM 2016)
- Reconstruct corrupted/incomplete packets by using protocol checksums as validation:
- Packet Reconstruction via Checksum Validation (Break In 2016)
- (dnscap): Extract data tunneled via dnscat2 from a DNS pcap. Decode base32 subdomain labels from DNS queries, strip the 9-byte dnscat2 protocol header from each chunk, deduplicate
- dnscat2 Traffic Reassembly from DNS PCAP (BSidesSF 2017)
- (Strange PDF): A PDF contains objects not referenced by the page tree. To reveal hidden content: (1) examine raw PDF objects with qpdf --show-xref or a text editor, (2) identify un
- Unreferenced PDF Objects with Hidden Pages (SharifCTF 7 2016)
- PCAP contains a PKCS12 (.p12/.pfx) file transmitted over UDP. Extract the private key from the PKCS12 container, then load it into Wireshark to decrypt the RDP session and recover
- RDP Session Decryption via Extracted PKCS12 Key (HITB 2017)
- Extract the RADIUS authenticator hash from a PCAP using radius2john.pl, crack the shared secret with john, then enter the cracked secret in Wireshark to decrypt obfuscated password
- RADIUS Shared Secret Cracking (UConn CyberSEED 2017)
- visible in the shellcode. Extract the key from the first 32 bytes of the TCP stream and decrypt the remainder.
- RC4 Stream Identification in Shellcode PCAP (CODE BLUE 2017)
- An attacker exfiltrates data inside ICMP echo replies by modulating the server's response time. Latency under 200 ms encodes "ignore" (frame), 200–1000 ms encodes binary 0, and >10
- ICMP Ping Time-Delay Covert Channel (DefCamp 2018)

## Tools

python, tshark, pycryptodome, file, wireshark, hashcat, strings, qpdf, openssl, john, tcpdump

## Phases

### analysis: Recognize ICMP Ping Time-Delay Covert Channel (DefCamp 2018)

An attacker exfiltrates data inside ICMP echo replies by modulating the server's response time. Latency under 200 ms encodes "ignore" (frame), 200–1000 ms encodes binary 0, and >1000 ms encodes binary 1. Reconstruct the data by pairing each request with its reply (matching icmp.ident/icmp.seq) and converting the time delta to bits.

### exploitation: ICMP Ping Time-Delay Covert Channel (DefCamp 2018)

Apply the documented icmp ping time-delay covert channel (defcamp 2018) technique with challenge-specific parameters and inspect the result.

```python
from scapy.all import rdpcap, ICMP
pkts = rdpcap("broken_tv.pcap")
pairs = {}
for p in pkts:
    if ICMP in p and p[ICMP].type == 8:          # echo request
        pairs[p[ICMP].seq] = p.time
bits = []
for p in pkts:
    if ICMP in p and p[ICMP].type == 0:          # echo reply
        dt = p.time - pairs[p[ICMP].seq]
        if dt  1.0 else "0")
data = int("".join(bits), 2).to_bytes(len(bits)//8, "big")
print(data)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/network-advanced.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#packet-interval-timing-based-encoding-ehax-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#ntlmv2-hash-cracking-from-pcap-pragyan-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#tcp-flag-covert-channel-bearcatctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#dns-query-name-last-byte-steganography-utctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#multi-layer-pcap-with-xor-zip-utctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#brotli-decompression-bomb-seam-analysis-bearcatctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#smb-rid-recycling-via-lsarpc-midnight-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#timeroasting-ms-sntp-hash-extraction-midnight-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#icmp-payload-steganography-with-byte-rotation-hackim-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#packet-reconstruction-via-checksum-validation-break-in-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#dnscat2-traffic-reassembly-from-dns-pcap-bsidessf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#unreferenced-pdf-objects-with-hidden-pages-sharifctf-7-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#rdp-session-decryption-via-extracted-pkcs12-key-hitb-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#radius-shared-secret-cracking-uconn-cyberseed-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#rc4-stream-identification-in-shellcode-pcap-code-blue-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-forensics/network-advanced.md#icmp-ping-time-delay-covert-channel-defcamp-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
