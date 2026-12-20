---
id: gap-stego-dns-stego
name: DNS covert channel
description: Extract encoded data from DNS query names, TXT records, and response payloads.
category: stego
triggers: [dns stego, dns tunnel, txt record, covert channel]
tools: [tshark, strings]
artifacts: [.pcap, .pcapng]
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-hash-length-extension-attack-045c4b]
references: [skill:stego-category-overview, skill:challenge-hash-length-extension-attack-045c4b]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# DNS covert channel

## Steps

### 1. Dump query names and TXT data

```bash
tshark -r "{attachment}" -Y dns -T fields -e dns.qry.name -e dns.txt 2>/dev/null | head -100
tshark -r "{attachment}" -Y dns -T fields -e dns.qry.name 2>/dev/null \
  | tr '.' '\n' | grep -aE '^[A-Za-z0-9_-]{8,}$' | head -60
```

### 2. Decode candidates

```bash
tshark -r "{attachment}" -Y dns -T fields -e dns.qry.name 2>/dev/null \
  | tr '.' '\n' | base32 -d 2>/dev/null | head -c 2000 || true
```

For many equal-length labels under one suffix, use the MCP tool
`decode_dns_exfil(challenge_id=..., pcap_path=...)`: it strips `NNN-` indices,
deduplicates retransmits, tries base32/base32hex/hex/base64url/base36, checks
the `e-<count>-<crc32>` footer, and tries zlib/gzip/zip. See
`forensics/dns-label-exfil` for the standalone recipe.

## Expected

Base32/hex/base64 chunks in DNS labels, or the flag in a TXT record.
