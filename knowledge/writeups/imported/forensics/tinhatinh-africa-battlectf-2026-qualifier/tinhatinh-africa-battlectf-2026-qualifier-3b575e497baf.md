# Operation BLACKHOLE 1 — tracking the flood source by volume direction

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-550C1E5B9F9CFF7B`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: BLACKHOLE1.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

Acme Corp was hit by a DDoS attack; the SOC team recorded all traffic during the incident into CTF1.pcapng. Question 1 asks for the IP address of the attacking machine. All 8 questions of the series share this single capture, so the triage below is reused by the later writeups.

## Concept

The endpoint table shows that almost all traffic revolves around just two addresses: Both candidates carry roughly 7.4k packets, so the packet count alone cannot separate them. The difference is in the direction of volume: {target_ip} sends 2 427 kB but receives only 429 kB, so it is the responder; {target_ip} sends 431 kB and receives 2 410 kB, so it is the initiator that absorbs the replies. "one side issues small requests, the other returns bulk data" is the shape of a flood aimed at a single service.

## Objective

Reproduce the documented solution for Operation BLACKHOLE 1 — tracking the flood source by volume direction and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Solution
- Solution (command 2)
- Result

## Tools

wireshark, tshark, responder

## Phases

### analysis: Analysis

The endpoint table shows that almost all traffic revolves around just two addresses: Both candidates carry roughly 7.4k packets, so the packet count alone cannot separate them. The difference is in the direction of volume: {target_ip} sends 2 427 kB but receives only 429 kB, so it is the responder; {target_ip} sends 431 kB and receives 2 410 kB, so it is the initiator that absorbs the replies. "one side issues small requests, the other returns bulk data" is the shape of a flood aimed at a si

**Expected:** Number of packets:   7665
Capture duration:    1060.814057483 seconds
Earliest packet time: 2026-09-17 17:40:33.888190960
...
| Packets | |  Bytes  | | Tx Packets | | Tx Bytes | | Rx Packets | | Rx Bytes |
{target_ip}                 7463   2857 kB          3450      2427 kB           4013      429 kB
{target_ip}               7394   2841 kB          4032      431 kB            3362      2410 kB
{target_ip}                53    14 kB             0        0 bytes            53       14 kB
{target_ip}                  30  2700 bytes         15     1350 bytes           15     1350 bytes

### exploitation: Solution

Step 1 - Aggregate conversations to find the dominant pair. The IPv4 conversations table shows the pair with the largest packet count: 7 356 of the 7 665 packets belong to this pair, and it starts exactly at capture t = 0. Step 2 - Establish direction with TCP flags. A SYN without ACK is a connection open, sent only by the active side: All 668 connection attempts toward port 8000 are initiated by {target_ip}; {target_ip} only appears with SYN-ACK. Combined with the volume direction from the

```bash
tshark -r CTF1.pcapng -q -z conv,ip | head -8
```

**Expected:** {target_ip}   {target_ip}   3344 2407 kB   4012 429 kB   7356 2836 kB   0.000000000   83.2457
{target_ip}     {target_ip}   0  0 bytes     52  14 kB     52   14 kB   6.362195476  534.8808
...
668 {target_ip}

### exploitation: Solution (command 2)

Step 1 - Aggregate conversations to find the dominant pair. The IPv4 conversations table shows the pair with the largest packet count: 7 356 of the 7 665 packets belong to this pair, and it starts exactly at capture t = 0. Step 2 - Establish direction with TCP flags. A SYN without ACK is a connection open, sent only by the active side: All 668 connection attempts toward port 8000 are initiated by {target_ip}; {target_ip} only appears with SYN-ACK. Combined with the volume direction from the

```bash
tshark -r CTF1.pcapng -Y 'tcp.flags.syn==1 && tcp.flags.ack==0 && tcp.dstport==8000' \
  -T fields -e ip.src | sort | uniq -c
```

**Expected:** {target_ip}   {target_ip}   3344 2407 kB   4012 429 kB   7356 2836 kB   0.000000000   83.2457
{target_ip}     {target_ip}   0  0 bytes     52  14 kB     52   14 kB   6.362195476  534.8808
...
668 {target_ip}

### analysis: Result

Submitted on ctf.bugpwn.com and accepted.

**Expected:** {target_ip}

### analysis: Reproduce

Requires Wireshark ≥ 4.x, or tshark/capinfos on PATH.

```bash
cd "operation-blackhole-1"
bash triage.sh CTF1.pcapng          # toan bo so lieu dung cho 8 cau
```

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `BLACKHOLE1.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
