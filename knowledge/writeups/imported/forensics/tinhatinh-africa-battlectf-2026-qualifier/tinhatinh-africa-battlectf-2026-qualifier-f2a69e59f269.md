# Operation BLACKHOLE 3 — the non-standard port carrying the HTTP flood

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-03727EF722438DFB`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: BLACKHOLE3.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

Question 3 of the series: name the TCP port the HTTP attack targets. The general triage of the capture lives in operation-blackhole-1.

## Concept

All HTTP in the capture flows between exactly two addresses, {target_ip} {target_ip} (7 356 of 7 665 packets). There is no traffic on port 80 or 443, so the flooded service runs on a non-standard port. The conv,tcp table lists 668 conversations, every one of the form {target_ip}: {target_ip}:8000.

## Objective

Reproduce the documented solution for Operation BLACKHOLE 3 — the non-standard port carrying the HTTP flood and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

tshark

## Phases

### exploitation: Solution

Step 1 - Count destination ports of HTTP requests over TCP. A single port, with no second value present. Step 2 - Separate the UDP part to avoid confusing it with SSDP. The remaining 45 requests (which together with 668 make up 713) sit on UDP/1900, as eliminated above. Step 3 - Verify from the responding side. http.response yields 667 200 and one 404, all with tcp.srcport == 8000 and ip.src == {target_ip}; the response count matches the number of SYN connections to that same port.

```bash
tshark -r CTF1.pcapng -Y 'http.request && tcp' \
  -T fields -e tcp.dstport | sort | uniq -c
```

**Expected:** 668 8000
...
45 1900

### exploitation: Solution (command 2)

Step 1 - Count destination ports of HTTP requests over TCP. A single port, with no second value present. Step 2 - Separate the UDP part to avoid confusing it with SSDP. The remaining 45 requests (which together with 668 make up 713) sit on UDP/1900, as eliminated above. Step 3 - Verify from the responding side. http.response yields 667 200 and one 404, all with tcp.srcport == 8000 and ip.src == {target_ip}; the response count matches the number of SYN connections to that same port.

```bash
tshark -r CTF1.pcapng -Y 'http.request && udp' \
  -T fields -e udp.dstport | sort | uniq -c
```

**Expected:** 668 8000
...
45 1900

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `BLACKHOLE3.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/BLACKHOLE3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
