# Operation BLACKHOLE 2 — naming the flooded host from SYN destinations

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AAA0F9F1BD27E788`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: BLACKHOLE2.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

Same capture CTF1.pcapng from the Acme Corp DDoS incident. Question 2 asks for the IP address of the target. The full triage of the capture lives in operation-blackhole-1; this writeup only covers identifying the called side.

## Concept

The endpoint table leaves exactly two candidates, and the direction of volume already says who answers: {target_ip} sends 2 427 kB while receiving only 429 kB. A host returning roughly 5.6 times the data it takes in is serving content, not issuing requests.

## Objective

Reproduce the documented solution for Operation BLACKHOLE 2 — naming the flooded host from SYN destinations and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Solution
- Solution (command 2)

## Tools

tshark

## Phases

### analysis: Analysis

The endpoint table leaves exactly two candidates, and the direction of volume already says who answers: {target_ip} sends 2 427 kB while receiving only 429 kB. A host returning roughly 5.6 times the data it takes in is serving content, not issuing requests.

**Expected:** | Packets | |  Bytes  | | Tx Packets | | Tx Bytes | | Rx Packets | | Rx Bytes |
{target_ip}                 7463   2857 kB          3450      2427 kB           4013      429 kB
{target_ip}               7394   2841 kB          4032      431 kB            3362      2410 kB

### exploitation: Solution

Step 1 - Read the destination of the connection-open packets. A SYN without ACK names the callee: All 668 connection attempts target the same address. Step 2 - Confirm the service role from the responding side. If {target_ip} is the target, it must be the side emitting HTTP responses: Every one of the capture's 668 HTTP responses originates from this address, matching the connection count from Step 1 exactly. Step 3 - Verification. Two independent measurements (outgoing TCP flags, incoming HTTP

```bash
tshark -r CTF1.pcapng \
  -Y 'tcp.flags.syn==1 && tcp.flags.ack==0 && tcp.dstport==8000' \
  -T fields -e ip.dst | sort | uniq -c
```

**Expected:** 668 {target_ip}
...
667 {target_ip} 200
      1 {target_ip} 404

### exploitation: Solution (command 2)

Step 1 - Read the destination of the connection-open packets. A SYN without ACK names the callee: All 668 connection attempts target the same address. Step 2 - Confirm the service role from the responding side. If {target_ip} is the target, it must be the side emitting HTTP responses: Every one of the capture's 668 HTTP responses originates from this address, matching the connection count from Step 1 exactly. Step 3 - Verification. Two independent measurements (outgoing TCP flags, incoming HTTP

```bash
tshark -r CTF1.pcapng -Y 'http.response' \
  -T fields -e ip.src -e http.response.code | sort | uniq -c
```

**Expected:** 668 {target_ip}
...
667 {target_ip} 200
      1 {target_ip} 404

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `BLACKHOLE2.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
