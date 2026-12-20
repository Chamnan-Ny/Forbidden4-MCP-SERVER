# Operation BLACKHOLE 7 — Counting HTTP requests in the capture

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04D6D343FC72F701`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: BLACKHOLE7.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE7.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

Question 7 of the series: how many HTTP requests the capture contains. The phrase "does the capture contain" asks about the whole file, not only the flood.

## Concept

The protocol hierarchy shows two relevant lines: http covers 1336 frames. If every request is paired with one response, 1336/2 = 668 requests, and the data-text-lines: 668 count matches the number of responses carrying a body. However, Wireshark dissects SSDP using the HTTP dissector's own fields, so a higher-level request counter will exceed 668.

## Objective

Reproduce the documented solution for Operation BLACKHOLE 7 — Counting HTTP requests in the capture and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file, wireshark, tshark

## Phases

### analysis: Analysis

The protocol hierarchy shows two relevant lines: http covers 1336 frames. If every request is paired with one response, 1336/2 = 668 requests, and the data-text-lines: 668 count matches the number of responses carrying a body. However, Wireshark dissects SSDP using the HTTP dissector's own fields, so a higher-level request counter will exceed 668.

**Expected:** ip
    tcp
      http                             frames:1336 bytes:2324378
        data-text-lines                frames:668  bytes:2121586
    udp
      ssdp                             frames:45   bytes:9315

### exploitation: Solution

Step 1 - Request counter over the whole capture. Step 2 - Decompose the total to be sure 713 is not a double count. 668 + 45 = 713. Checking per transport confirms the surplus is UDP: Step 3 - Verify there is no double counting. Count the literal GET bytes inside TCP payloads: 668 frames contain a GET line, matching the HTTP-over-TCP request count exactly, cross-checking the dissector count for this capture. Counting frames containing a string is not a general validation of every reassembly or r

```bash
tshark -r CTF1.pcapng -Y 'http.request' 2>/dev/null | wc -l
```

**Expected:** 713
...
668 GET
     45 M-SEARCH
...
668 8000
     45 1900
...
668

### exploitation: Solution (command 2)

Step 1 - Request counter over the whole capture. Step 2 - Decompose the total to be sure 713 is not a double count. 668 + 45 = 713. Checking per transport confirms the surplus is UDP: Step 3 - Verify there is no double counting. Count the literal GET bytes inside TCP payloads: 668 frames contain a GET line, matching the HTTP-over-TCP request count exactly, cross-checking the dissector count for this capture. Counting frames containing a string is not a general validation of every reassembly or r

```bash
tshark -r CTF1.pcapng -Y 'http.request' \
  -T fields -e http.request.method | sort | uniq -c
```

**Expected:** 713
...
668 GET
     45 M-SEARCH
...
668 8000
     45 1900
...
668

### exploitation: Solution (command 3)

Step 1 - Request counter over the whole capture. Step 2 - Decompose the total to be sure 713 is not a double count. 668 + 45 = 713. Checking per transport confirms the surplus is UDP: Step 3 - Verify there is no double counting. Count the literal GET bytes inside TCP payloads: 668 frames contain a GET line, matching the HTTP-over-TCP request count exactly, cross-checking the dissector count for this capture. Counting frames containing a string is not a general validation of every reassembly or r

```bash
tshark -r CTF1.pcapng -Y 'http.request && tcp' -T fields -e tcp.dstport | sort | uniq -c
tshark -r CTF1.pcapng -Y 'http.request && udp' -T fields -e udp.dstport | sort | uniq -c
```

**Expected:** 713
...
668 GET
     45 M-SEARCH
...
668 8000
     45 1900
...
668

### analysis: Result

Confirmation status: measured directly from the capture; 713 was submitted and accepted. The 668 candidate (TCP flood only) is eliminated because it misses the 45 SSDP requests the HTTP dissector still counts.

**Expected:** 713

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `BLACKHOLE7.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE7.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
