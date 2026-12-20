---
name: pcap-http-objects
description: Extract HTTP objects, credentials, and flag candidates from a packet capture.
category: forensics
triggers: [pcap, pcapng, wireshark, tshark, http, packet capture]
tools: [tshark, strings, grep, file]
artifacts: [.pcap, .pcapng, .cap]
requires: [attachment]
auto: true
trusted: true
priority: 72
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-wireshark-doo-dooo-do-doo-8b38a3]
references: [skill:forensics-category-overview, skill:challenge-wireshark-doo-dooo-do-doo-8b38a3]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# PCAP HTTP object extraction

Use this when the challenge includes a `.pcap`/`.pcapng` or mentions Wireshark, HTTP traffic, or packet capture.

## Steps

### 1. Triage the whole capture first

```bash
tshark -r "{attachment}" -q -z io,phs 2>/dev/null | head -80
tshark -r "{attachment}" -Y 'bootp.option.hostname' -T fields \
  -e frame.time_epoch -e ip.src -e bootp.option.hostname -e bootp.hw.mac_addr 2>/dev/null
```

Record the victim hostname; malware KDFs often include it. The MCP tool
`pcap_triage` exports objects, clusters DNS labels, extracts DHCP hostnames/TLS
SNI, and returns a host timeline in one call. `forensics_autotriage` additionally
decodes the top DNS cluster and unpacks contained pyc stages.

### 2. Export HTTP objects

```bash
mkdir -p "{workspace}/pcap-http"
tshark -r "{attachment}" --export-objects http,"{workspace}/pcap-http" 2>/dev/null || true
find "{workspace}/pcap-http" -maxdepth 1 -type f -printf '%f %s bytes\n' 2>/dev/null | head -50
```

### 3. Scan the capture and exported files

```bash
strings -a "{attachment}" 2>/dev/null | grep -Ei 'flag|ctf|secret|token|passwd|password' | head -100 || true
grep -RaoE '[A-Za-z0-9_]{2,24}\{[^}]{4,160}\}' "{workspace}/pcap-http" 2>/dev/null | head -50 || true
```

### 4. Follow streams if objects are empty

```bash
tshark -r "{attachment}" -Y http -T fields -e http.host -e http.request.uri -e http.file_data 2>/dev/null | head -80 || true
```

## Expected

Exported files, HTTP request paths, credentials, or a flag in the capture/objects.

## Failure modes

- No HTTP: try DNS, FTP, SMB, or TLS streams.
- Encrypted TLS: look for a keylog file or use the TLS skill.
- Large capture: filter with `-Y http` or `-Y dns` before exporting.
