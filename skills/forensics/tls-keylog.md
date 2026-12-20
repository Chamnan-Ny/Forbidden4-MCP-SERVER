---
id: gap-forensics-tls-keylog
name: TLS decryption with key logs
description: Decrypt TLS traffic using an SSLKEYLOGFILE and inspect HTTP objects.
category: forensics
triggers: [tls, sslkeylog, https, decrypt]
tools: [tshark, strings]
artifacts: [.pcap, .pcapng]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-brim-f1d37e]
references: [skill:forensics-category-overview, skill:challenge-brim-f1d37e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# TLS keylog

## Steps

### 1. Locate the key log

```bash
find "{workspace}" -type f \( -name '*.keylog' -o -name 'SSLKEYLOGFILE*' -o -name '*.log' \) -maxdepth 3 -print 2>/dev/null | head -20
```

### 2. Decrypt and export HTTP

```bash
KEYLOG=$(find "{workspace}" -type f -name '*.keylog' -print -quit)
if [ -n "$KEYLOG" ]; then
  tshark -r "{attachment}" -o "tls.keylog_file:$KEYLOG" -Y http \
    -T fields -e http.host -e http.request.uri -e http.file_data 2>/dev/null | head -80
fi
strings -a "{attachment}" | grep -aE 'flag\{|GET /|POST /' | head -60
```

## Expected

Decrypted HTTPS requests, tokens, or the flag.
