# Pauses Speak Louder — Full Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93360A51C0681D1B`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Pauses_Speak_Louder/pauses-speak-louder-writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Pauses_Speak_Louder/pauses-speak-louder-writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** HackCTF (Hacklido)
**Difficulty:** 

## Description

Our IDS captured two minutes of traffic from a compromised workstation. Nobody saw anything leave. The attacker used no exploit kit, no known C2, and no encryption you can spot in the wire. Recover what was exfiltrated. Hint: *The message is in the packets. The key is in the pauses.* File: capture.pcap (185,843 bytes, pcap v2.4, Ethernet)

## Concept

Reproduce the documented solution for Pauses Speak Louder — Full Writeup and recover the flag.

## Objective

Reproduce the documented solution for Pauses Speak Louder — Full Writeup and recover the flag.

## Prerequisites

- Python 3 with scapy, pycryptodome, numpy, Pillow No Wireshark/tshark was available in my sandbox, so everything was done with scapy. Install: pip install scapy pycryptodome numpy pillow --break-system-packages

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 11/11 snippets parsed; none executed.

## Indicators

- 2. TL;DR Solve Chain
- 3. Environment and Tools
- 4.1 Basic info
- 4.2 Flow summary

## Tools

python, file, wireshark, tshark, pycryptodome

## Phases

### exploitation: 2. TL;DR Solve Chain

Perform the documented 2. TL;DR Solve Chain step.

Documented artifact:
capture.pcap
 ├─ DNS queries from {target_ip} to update.cdn-sync.net
 │     └─ gap between queries: ~0.2s = 0, ~0.55s = 1  ──► 128 bits ──► AES-128 KEY
 └─ ICMP echo requests from {target_ip}
       └─ payload = [2-byte index][900 bytes data]
             └─ order by index, strip index ──► 46,128 bytes ciphertext
                   └─ AES-128-CBC (IV = first 16 bytes, key from timing)
                         └─ zlib stream (78 da) ──► 46,080 bytes of "noise"
                               └─ bit-plane 0 (LSB) reshaped 96 x 480
                                     └─ XOR with row parity ──► bitmap text ──► FLAG

### analysis: 3. Environment and Tools

Python 3 with scapy, pycryptodome, numpy, Pillow No Wireshark/tshark was available in my sandbox, so everything was done with scapy.

```bash
pip install scapy pycryptodome numpy pillow --break-system-packages
```

### analysis: 4.1 Basic info

Perform the documented 4.1 Basic info step.

```bash
file capture.pcap
# pcap capture file, microsecond ts (little-endian) - version 2.4 (Ethernet, capture length 65535)
```

### analysis: 4.2 Flow summary

Result: Observations: Only two protocols: DNS and ICMP echo. No TCP, no HTTP, no TLS. Nothing "looks" like exfiltration. Three hosts, so likely one real channel and two decoys. {target_ip} and {target_ip} send a lot more DNS than .7. Every host sends exactly 52 ICMP packets, which is suspicious (uniform, generated).

```python
from scapy.all import *
from collections import Counter

pk = rdpcap('capture.pcap')
print(len(pk))                       # 564 packets
c = Counter()
for p in pk:
    if IP in p:
        proto = 'TCP' if TCP in p else 'UDP' if UDP in p else 'ICMP' if ICMP in p else str(p[IP].proto)
        dport = p[TCP].dport if TCP in p else p[UDP].dport if UDP in p else 0
        c[(p[IP].src, p[IP].dst, proto, dport)] += 1
for k, v in c.most_common():
    print(v, k)
print(pk[0].time, pk[-1].time)       # ~100 seconds of traffic
```

### analysis: 5.1 Query names per host

Findings: .5 and .6 both repeatedly query update.cdn-sync.net (129 queries each), interleaved with background names (time.example.org, wpad.corp.local, ntp.pool.net, mail.corp.local). .7 only queries background names. It's pure noise. The suspicious domain name is always identical, so the data is not in the name. All DNS packets are 79 bytes.

```python
for src in ['{target_ip}', '{target_ip}', '{target_ip}']:
    print('=====', src)
    n = 0
    for p in pk:
        if IP in p and p[IP].src == src and UDP in p:
            q = p[DNS].qd.qname.decode()
            print(round(float(p.time) - 1760000000, 4), q)
            n += 1
            if n > 25: break
```

### analysis: 5.2 Check header fields for hidden data

I dumped DNS ID, UDP source port, IP ID, TTL, TOS, flags and qtype for the 129 queries from .5: DNS ID and source port: uniformly random, no structure (decoded as bytes → junk). IP ID = 1, TTL = 64, TOS = 0, qtype = A, length = 79 for all. Conclusion: DNS headers carry no data. The only remaining variable is time, which matches the hint ("the key is in the pauses").

```python
rows = []
for p in pk:
    if IP in p and p[IP].src == '{target_ip}' and UDP in p and p[DNS].qd \
       and p[DNS].qd.qname == b'update.cdn-sync.net.':
        rows.append((float(p.time) - 1760000000, p[DNS].id, p[UDP].sport,
                     p[IP].id, p[IP].ttl, p[IP].tos, p[DNS].qd.qtype, len(p)))
```

### analysis: 6. Step 3 — Analyse inter-arrival times (the timing channel)

Compute the gap between consecutive update.cdn-sync.net queries from each of .5 and .6: So: .5 = real covert timing channel (two-symbol: short vs long). .6 = decoy that mimics the same traffic with random timing. 129 queries gives 128 gaps = 128 bits = 16 bytes. That size matches an AES-128 key exactly (a good sign it's a key, as the hint says).

```python
import collections

for src in ['{target_ip}', '{target_ip}']:
    ts = [float(p.time) for p in pk
          if IP in p and p[IP].src == src and UDP in p and p[DNS].qd
          and p[DNS].qd.qname == b'update.cdn-sync.net.']
    d = [round(b - a, 3) for a, b in zip(ts, ts[1:])]
    print(src, len(ts), 'queries ->', len(d), 'gaps')
    print(sorted(collections.Counter(round(x, 1) for x in d).items()))
```

### exploitation: 6.1 Decoding the bits

Threshold at 0.37 s (the midpoint of the empty gap between 0.24 and 0.51): Convention used: short = 0, long = 1, MSB first. Output is not readable text, which is consistent with it being a binary key, not the message.

```python
ts = [float(p.time) for p in pk
      if IP in p and p[IP].src == '{target_ip}' and UDP in p and p[DNS].qd
      and p[DNS].qd.qname == b'update.cdn-sync.net.']
gaps = [b - a for a, b in zip(ts, ts[1:])]
bits = ''.join('1' if g > 0.37 else '0' for g in gaps)
print(bits)
# 00000011000011010010010110011110011110111110001111101111111011001010010100010111100001001000100011001101101100011011101010110101

key = bytes(int(bits[i:i+8], 2) for i in range(0, 128, 8))
print(key.hex())
# 030d259e7be3efeca5178488cdb1bab5
```

**Expected:** Output is not readable text, which is consistent with it being a binary key, not the message.

### analysis: 7. Step 4 — Inspect the ICMP payloads (the "message")

Findings: Each host: 52 echo requests, seq = 0..51. Payload is 902 bytes for seq 0–50 and 230 bytes for seq 51 (last chunk). The first 2 bytes of the payload equal the sequence number (big-endian). This is a chunk index. The remaining bytes (900 + 228) are high entropy (~7.996 bits/byte). Arrival order is shuffled relative to seq, so the data must be reassembled by index, not by time. ICMP id is 0x4748 for .5/.6 and 0x4749 for .7 (not useful). Reassembly: 46,128 = 16 x 2,883. The total is an exa

```python
for src in ['{target_ip}', '{target_ip}', '{target_ip}']:
    ch = {}
    for p in pk:
        if IP in p and p[IP].src == src and ICMP in p:
            ch[p[ICMP].seq] = bytes(p[ICMP].payload)
    print(src, len(ch), sorted(ch)[:3], sorted(ch)[-3:], set(len(v) for v in ch.values()))
    print(' index matches first 2 bytes:', all(int.from_bytes(ch[k][:2], 'big') == k for k in ch))
```

**Expected:** output (AES-128 matches the 16-byte timing key).

### analysis: 7. Step 4 — Inspect the ICMP payloads (the "message") (command 2)

Findings: Each host: 52 echo requests, seq = 0..51. Payload is 902 bytes for seq 0–50 and 230 bytes for seq 51 (last chunk). The first 2 bytes of the payload equal the sequence number (big-endian). This is a chunk index. The remaining bytes (900 + 228) are high entropy (~7.996 bits/byte). Arrival order is shuffled relative to seq, so the data must be reassembled by index, not by time. ICMP id is 0x4748 for .5/.6 and 0x4749 for .7 (not useful). Reassembly: 46,128 = 16 x 2,883. The total is an exa

```python
ch = {p[ICMP].seq: bytes(p[ICMP].payload) for p in pk
      if IP in p and p[IP].src == '{target_ip}' and ICMP in p}
ct = b''.join(ch[k][2:] for k in sorted(ch))
print(len(ct), len(ct) % 16)   # 46128, 0
```

**Expected:** output (AES-128 matches the 16-byte timing key).

### analysis: 8.5 The breakthrough: use PKCS7 padding validity as the oracle

Content-independent test: after decrypting, a correctly decrypted final block with PKCS7 padding ends in n copies of byte n. A random wrong key passes this with a chance of about 1/256 for pad 01, and astronomically less for larger pads. For CBC the plaintext blocks 1..N do not depend on the IV (P_i = D(C_i) XOR C_(i-1)), so I could check the padding without knowing the IV: Scanning all combinations produced exactly one convincing hit: Eleven correct padding bytes by chance is about 2^-88. This

```python
from Crypto.Cipher import AES

def padok(b):
    n = b[-1]
    return 1 <= n <= 16 and b[-n:] == bytes([n]) * n

def cbc_tail_ok(key, c):
    n = len(c) // 16 * 16
    D = AES.new(key, AES.MODE_ECB).decrypt(c[:n])
    pt = b''.join(bytes(a ^ b for a, b in zip(D[i:i+16], c[i-16:i])) for i in range(16, n, 16))
    return padok(pt), pt[-32:]
```

### analysis: 8.6 Finding the IV

Since CBC and the first block is unknown, I tried both common conventions: IV = 16 zero bytes → first block garbled (output only becomes sane from offset 16) IV = first 16 bytes of the ciphertext (prepended IV) → plaintext starts cleanly with 78 da So the ciphertext layout is IV || AES-CBC(key, IV, plaintext). 78 da is a zlib header (best compression level).

```python
from Crypto.Util.Padding import unpad
pt = unpad(AES.new(key, AES.MODE_CBC, ct[:16]).decrypt(ct[16:]), 16)
print(len(pt), pt[:2].hex())    # 46101  78da
```

**Expected:** output only becomes sane from offset 16) IV = first 16 bytes of the ciphertext (prepended IV) → plaintext starts cleanly with 78 da So the ciphertext layout is IV || AES-CBC(key, IV, plaintext).

## Lessons Learned

- Packet timing is invisible to payload-only inspection but trivially machine-readable.
- Same domain, same packet count, same sizes.
- Look for the distribution that is *non-random* (bimodal vs uniform).
- Don't rely on content heuristics to validate decryption.
- Compressed or stego-bearing plaintext looks random.
- Use a structure-based oracle such as PKCS7 padding validity, which also works for CBC without knowing the IV.

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Pauses_Speak_Louder/pauses-speak-louder-writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Pauses_Speak_Louder/pauses-speak-louder-writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
