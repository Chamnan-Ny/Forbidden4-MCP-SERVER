# Sequel Dump

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22FF9DBF949204CF`
> Repository: Elyasuuuuu/write-up
> Original path: TryHackMe/Sequel Dump.md
> Source: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/Sequel%20Dump.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

A wave of suspicious HTTP requests hit a database-backed search application. Analysts suspect sqlmap performed a blind boolean SQL injection, leaking data character by character. A PCAP (challenge.pcapng) is your only evidence. This is a pure forensics room: you do not exploit the live app. You reverse the attack from the wire and recover what was stolen — including the flag hidden in the last dumped row. Objectives: Connect to the correct TryHackMe VPN (Premium lab network) Transfer challenge.pcapng off the room VM Identify sqlmap blind SQLi patterns in HTTP traffic Map true/false responses to binary-search thresholds Rebuild profile_db.profiles and extract the flag

## Concept

Or browse to http://:8080/ and click the file. Troubleshooting: If port 8080 is closed, the HTTP server is not running on the VM yet. Port 80 on these boxes is typically WebSockify (noVNC), not a file server.

## Objective

Reproduce the documented solution for Sequel Dump and recover the flag.

## Prerequisites

- Install: sudo apt install -y tshark python3-scapy

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- VPN and machine access
- VPN and machine access (command 2)
- On the room VM (terminal)
- On your analysis machine (VPN connected)

## Tools

sqlmap, curl, python, file, wireshark, tshark

## Phases

### analysis: VPN and machine access

The room VM lives on the Premium lab network (10.129.x.x). The KoTH VPN (ElyasuuuuuKOTH.ovpn) routes other subnets (10.10.x, 10.101.x, …) but not 10.129.x — ping will fail until you switch profiles. Use the Premium OpenVPN config from your TryHackMe account (e.g. eu-west-3--premium.ovpn): Verify routing and reachability: Deploy the machine from the room page and note the assigned IP.

```bash
# Stop KoTH VPN if active
sudo kill $(cat /tmp/koth-vpn.pid 2>/dev/null)

# Start Premium VPN
sudo openvpn --config ~/Bureau/eu-west-3--premium.ovpn --disable-dco --daemon \
  --log /tmp/thm-premium-vpn.log --writepid /tmp/thm-premium-vpn.pid
```

### analysis: VPN and machine access (command 2)

The room VM lives on the Premium lab network (10.129.x.x). The KoTH VPN (ElyasuuuuuKOTH.ovpn) routes other subnets (10.10.x, 10.101.x, …) but not 10.129.x — ping will fail until you switch profiles. Use the Premium OpenVPN config from your TryHackMe account (e.g. eu-west-3--premium.ovpn): Verify routing and reachability: Deploy the machine from the room page and note the assigned IP.

```bash
ip route | grep 10.128        # expect {target_ip}/12 via tun0
ping -c 2
```

### analysis: On the room VM (terminal)

Leave this running. You should see challenge.pcapng in the directory listing.

```bash
cd ~/Desktop
python3 -m http.server 8080
```

### analysis: On your analysis machine (VPN connected)

Or browse to http://:8080/ and click the file. Troubleshooting: If port 8080 is closed, the HTTP server is not running on the VM yet. Port 80 on these boxes is typically WebSockify (noVNC), not a file server.

```bash
mkdir -p sequel-dump && cd sequel-dump
curl -O http://:8080/challenge.pcapng
ls -lh challenge.pcapng    # ~8–9 MB
```

### analysis: Stage 2 — Initial PCAP triage

Quick HTTP sample: Filter sqlmap traffic:

```bash
tshark -r challenge.pcapng -Y "http" -c 20
```

### analysis: Stage 2 — Initial PCAP triage (command 2)

Quick HTTP sample: Filter sqlmap traffic:

```bash
tshark -r challenge.pcapng -Y 'http.user_agent contains "sqlmap"' -c 5
```

### exploitation: Example decoded request

Meaning: *"Is ASCII character at position 54 of row 0's description greater than 99?"*

Documented artifact:
GET /search_app/search.php?query=1 AND ORD(MID((
  SELECT IFNULL(CAST(`description` AS NCHAR),0x20)
  FROM profile_db.`profiles`
  ORDER BY id LIMIT 0,1
),54,1))>99 HTTP/1.1

### exploitation: Binary search walkthrough (one character)

For position 41, row 6, description field, sqlmap sends: Result: ASCII 125 → }. Repeat for every position until the string ends.

Documented artifact:
...)>64   → 156 bytes (true)   → char > 64
...)>96   → 156 bytes (true)   → char > 96
...)>112  → 156 bytes (true)   → char > 112
...)>120  → 156 bytes (true)   → char > 120
...)>124  → 156 bytes (true)   → char > 124
...)>126  → 41 bytes  (false)  → char ≤ 126
...)>125  → 41 bytes  (false)  → char ≤ 125

### analysis: Option A — Python + Scapy (recommended)

Script logic: 1. Pair each HTTPRequest with its HTTPResponse on the same TCP stream. 2. Parse query= for MID position, LIMIT offset, column name, and >threshold. 3. Mark success when response body does not contain No results found. 4. Per (row, column, position), track [min, max] ASCII range from binary search. 5. Emit chr(max_threshold) and print the reconstructed table. Reference implementation: CarsonShaffer/THM-Sequel-Dump.

```bash
cd sequel-dump
# place challenge.pcapng here; script: blind_sqli_table_reconstruction.py
python3 blind_sqli_table_reconstruction.py
```

**Fallback:** when response body does not contain No results found.

### analysis: Option B — tshark export + parser

Build a parser that reads queries.csv, groups by row/column/position, and applies the same binary-search merge logic.

```bash
tshark -r challenge.pcapng \
  -Y 'http.request.uri contains "ORD%28MID%28%28SELECT" and http.response.code == 200' \
  -T fields -e frame.number -e http.content_length -e http.request.uri \
  -E separator=, -E quote=d \
  | python3 -c 'import sys, urllib.parse; [print(urllib.parse.unquote(line), end="") for line in sys.stdin]' \
queries.csv
```

## Lessons Learned

- Blind SQLi is loud on the wire — sqlmap generates thousands of near-identical probes with a distinctive User-Agent and ORD(MID()) pattern.
- A two-state oracle is enough — differing response bodies/lengths leak entire columns without ever showing query results.
- Binary search compresses the leak — ~7 requests per character instead of up to 95 linear probes.
- Forensics needs automation — Wireshark teaches the mechanics; Scapy/tshark scripts finish the job in seconds.
- VPN profile matters — Premium lab IPs (10.129.x) are unreachable on the KoTH VPN.

## Source

- Repository: `Elyasuuuuu/write-up`
- Path: `TryHackMe/Sequel Dump.md`
- Commit: `601933df3314a85d7fd873102befe0d8d300a458`
- URL: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/Sequel%20Dump.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
