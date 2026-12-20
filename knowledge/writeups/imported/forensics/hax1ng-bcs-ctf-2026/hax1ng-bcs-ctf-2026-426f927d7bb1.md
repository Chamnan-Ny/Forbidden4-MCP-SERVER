# WireTap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62A7E017F610A34F`
> Repository: hax1ng/bcs-ctf-2026
> Original path: network/wiretap/README.md
> Source: https://github.com/hax1ng/bcs-ctf-2026/blob/0fa033bed8311d2d33e6f1ba4046f641ceefeefe/network/wiretap/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

We intercepted network traffic from a compromised machine on our internal network. Our analysts reviewed it and say it's nothing but routine ICMP monitoring — just pings, nothing suspicious. But the incident-response team isn't convinced. Something was exfiltrated. Can you find out what? flag format: <REDACTED_FLAG>"Just pings, nothing suspicious" is CTF-speak for *look very closely at the pings*, and "something was exfiltrated" means stolen data is hidden in there somewhere. A pcap is a byte-for-byte recording of network traffic — the literal wiretap tape the challenge name points at.

## Concept

Reproduce the documented solution for WireTap and recover the flag.

## Objective

Reproduce the documented solution for WireTap and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/5 snippets parsed; none executed.

## Indicators

- Initial Analysis / Recon
- Initial Analysis / Recon (command 2)
- Initial Analysis / Recon (command 3)
- The Vulnerability / Core Concept

## Tools

python, file, wireshark, tshark

## Phases

### recon: Initial Analysis / Recon

What's in the box? A quick overview says it's 100% ICMP — 254 packets in ~16 seconds, nothing else: Who's talking to whom? The conversations table is the best first move on any capture (Wireshark: Statistics → Conversations → IPv4*). One pair stands out hard: {target_ip} ↔ {target_ip} traded 54 packets (exactly 27 each way) while every other pair tops out at 7. The .13.37 is "leet" hacker slang — not subtle. The other ~200 packets are all echo requests sprayed across unrelated hosts with zero repl

```bash
capinfos capture.pcap
Number of packets:   254
Capture duration:    15.888396 seconds

tshark -r capture.pcap -q -z io,phs
      icmp                               frames:254 bytes:24892
        hipercontracer                   frames:36 bytes:3528     # remember this line — it bites later
```

**Expected:** reveals three red flags: 1.

### recon: Initial Analysis / Recon (command 2)

What's in the box? A quick overview says it's 100% ICMP — 254 packets in ~16 seconds, nothing else: Who's talking to whom? The conversations table is the best first move on any capture (Wireshark: Statistics → Conversations → IPv4*). One pair stands out hard: {target_ip} ↔ {target_ip} traded 54 packets (exactly 27 each way) while every other pair tops out at 7. The .13.37 is "leet" hacker slang — not subtle. The other ~200 packets are all echo requests sprayed across unrelated hosts with zero repl

```bash
tshark -r capture.pcap -q -z conv,ip
{target_ip}    {target_ip}     54 packets   (27 each direction)
...                             ~100 other tiny conversations, none above 7 packets
```

**Expected:** reveals three red flags: 1.

### recon: Initial Analysis / Recon (command 3)

What's in the box? A quick overview says it's 100% ICMP — 254 packets in ~16 seconds, nothing else: Who's talking to whom? The conversations table is the best first move on any capture (Wireshark: Statistics → Conversations → IPv4*). One pair stands out hard: {target_ip} ↔ {target_ip} traded 54 packets (exactly 27 each way) while every other pair tops out at 7. The .13.37 is "leet" hacker slang — not subtle. The other ~200 packets are all echo requests sprayed across unrelated hosts with zero repl

Documented artifact:
2   {target_ip} -> {target_ip}  type 8  seq 0  dead0100000018abcd000001000000000f...
3   {target_ip} -> {target_ip}  type 0  seq 0  854bb67e3fc75a5a5d00396ba88136d9...   # reply doesn't echo!
17  {target_ip} -> {target_ip}  type 8  seq 1  dead02000100082eab0000008a33d008...   # .2 sends a *request*

**Expected:** reveals three red flags: 1.

### analysis: The Vulnerability / Core Concept

The stolen data is wrapped in three layers, like an onion: hidden in ping payloads, encrypted with a key the two machines negotiate on the wire, and compressed before encryption. Peel them one at a time. Layer 1 — the smuggler's protocol. Lining up all 27 tunnel messages reveals a fixed header. The tell that cracks it: in the first message the data decodes to 0x1000000000f = 2⁴⁰ + 15 = 1,099,511,627,791 (a prime), immediately followed by a small 5. A big prime next to a small generator is the ca

**Expected:** key       = SHA-256( s written as 8 big-endian bytes )
plaintext = DATA bytes (type 3, sorted by seq)  XOR  key (repeated)
loot      = gunzip(plaintext)

### exploitation: Exploitation

The full solve is in solve.py. Four steps: 1. Pull the tunnel messages out of the pings — raw bytes via scapy (dodging HiPerConTracer), keep only DE AD frames, unpack the header, and verify every CRC so we *know* the parse is right: 2. Read the handshake — INIT holds p, g, A (three u64s), ACK holds B: 3. Break DH — discrete log recovers a, then compute the shared secret exactly like the malware: 4. Decrypt and decompress — hash s into a key, XOR over the type-3 data in seq order, and gunzip:

```python
for pkt in rdpcap("capture.pcap"):
    if ICMP not in pkt:
        continue
    raw = bytes(pkt[ICMP].payload)
    if raw[:2] != b"\xde\xad":
        continue
    typ, seq, ln, crc = struct.unpack("!BHHH", raw[2:9])
    data = raw[9:9 + ln]
    assert crc16_ccitt_false(data) == crc, f"bad CRC on seq {seq}"
    msgs.append((typ, seq, data, pkt[IP].src))
```

### exploitation: Exploitation (command 2)

The full solve is in solve.py. Four steps: 1. Pull the tunnel messages out of the pings — raw bytes via scapy (dodging HiPerConTracer), keep only DE AD frames, unpack the header, and verify every CRC so we *know* the parse is right: 2. Read the handshake — INIT holds p, g, A (three u64s), ACK holds B: 3. Break DH — discrete log recovers a, then compute the shared secret exactly like the malware: 4. Decrypt and decompress — hash s into a key, XOR over the type-3 data in seq order, and gunzip:

```python
p, g, A = struct.unpack("!QQQ", init)
(B,)    = struct.unpack("!Q", ack)
```

### exploitation: Exploitation (command 3)

The full solve is in solve.py. Four steps: 1. Pull the tunnel messages out of the pings — raw bytes via scapy (dodging HiPerConTracer), keep only DE AD frames, unpack the header, and verify every CRC so we *know* the parse is right: 2. Read the handshake — INIT holds p, g, A (three u64s), ACK holds B: 3. Break DH — discrete log recovers a, then compute the shared secret exactly like the malware: 4. Decrypt and decompress — hash s into a key, XOR over the type-3 data in seq order, and gunzip:

```python
a = discrete_log(p, A, g)
assert pow(g, a, p) == A
shared = pow(B, a, p)
```

### flag_recovery: Flag Retrieval

The flag even spells out the whole challenge — ICMP covert channel + DH key exchange:

**Expected:** $ python3 solve.py
[+] 27 covert messages, all CRC-16/CCITT-FALSE valid
[+] DH params: p = 1099511627791 (= 2^40 + 15), g = 5
[+] A = 0xfb185e132d, B = 0x8a33d0088b
[+] a = 0x6a72a7d887  ->  shared secret = 
[+] key = SHA256(shared) = 50be53e4c62c7208ef5fe67059e50eb8c9042e08102320a553ef138bae8ee284
[+] 281 bytes decrypted, magic = 1f8b (gzip)
------------------------------------------------------------
CLASSIFIED - TOP SECRET
Operation: WIRETAP
Status: EXFILTRATION COMPLETE
Primary access code:

--- END OF TRANSMISSION ---
------------------------------------------------------------
[+] FLAG: 
...

## Lessons Learned

- "Just pings" is never just pings. ICMP payloads are a classic smuggling spot because firewalls wave them through
- Start with the conversations table (tshark -q -z conv,ip). It finds the one odd pair hiding in the noise in seconds.
- Don't trust protocol labels blindly. Wireshark mislabeled our payloads as HiPerConTracer; read raw bytes with
- Crypto is only as strong as its numbers. 40-bit Diffie–Hellman falls in ~2 seconds to sympy.ntheory.discrete_log
- Compress-then-encrypt hides what plaintext looks like. Score decryption attempts by magic bytes and successful
- Watch for decoys. Valid-looking packets (correct CRCs) can still be chaff — figure out which message types carry

## Source

- Repository: `hax1ng/bcs-ctf-2026`
- Path: `network/wiretap/README.md`
- Commit: `0fa033bed8311d2d33e6f1ba4046f641ceefeefe`
- URL: https://github.com/hax1ng/bcs-ctf-2026/blob/0fa033bed8311d2d33e6f1ba4046f641ceefeefe/network/wiretap/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
