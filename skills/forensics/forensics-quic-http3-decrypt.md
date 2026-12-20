---
id: forensics-quic-http3-decrypt
name: QUIC and HTTP/3 PCAP decryption
description: "Decrypt and parse QUIC/HTTP-3 captures using embedded or supplied TLS keylogs, qlog, and QUIC frame dissection; reconstruct streams, headers, and transfers."
category: forensics
triggers: ["quic", "http/3", "http3", "qlog", "sslkeylogfile", "quic pcap", "dcid", "scid", "0-rtt", "quic stream", "h3 headers"]
tools: ["python3"]
optional_tools: ["python3", "tshark", "wireshark", "editcap", "mergecap", "jq", "qvis"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, gap-forensics-tls-keylog]
references: [skill:forensics-category-overview, skill:gap-forensics-tls-keylog]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.rfc-editor.org/rfc/rfc9000"
source_license: "Reference-documentation"
---
# QUIC and HTTP/3 PCAP decryption

Use for UDP/443 QUIC captures, qlog files, or pcapng with embedded decryption secrets.

## Workflow

1. **Identify QUIC and keys.** Check UDP flows (often 443), QUIC long/short headers, version, DCID/SCID, Retry/Version Negotiation, and ALPN (`h3`, `hq-interop`). Search the pcap, adjacent files, or pcapng Decryption Secrets Blocks for `CLIENT_HANDSHAKE_TRAFFIC_SECRET`, `CLIENT_TRAFFIC_SECRET_0`, `SERVER_TRAFFIC_SECRET_0`, `EXPORTER_SECRET`. Also inspect memory/env/process artifacts for `SSLKEYLOGFILE` contents.
2. **Decrypt and decode.** Configure Wireshark/tshark TLS keylog: `tshark -r capture.pcapng -o tls.keylog_file:keys.log -Y quic -V`. If keys are in a pcapng DSB, Wireshark should decrypt automatically; otherwise merge/extract keys. Filter `quic` / `http3` and inspect frames (INITIAL, HANDSHAKE, 1-RTT, ACK, STREAM, CRYPTO, NEW_CONNECTION_ID, PADDING, CONNECTION_CLOSE).
3. **Reassemble HTTP/3.** Decode HEADERS/DATA frames, QPACK header blocks, request/response streams, server push, and control streams. Export or reassemble STREAM payloads/objects manually when Wireshark cannot export HTTP/3 objects.
4. **Use qlog if present.** Parse `.qlog`/`.sqlog` JSON for packet/frame events, connection IDs, RTT/loss, stream IDs, and endpoints; correlate with pcap timestamps and keys.
5. **Verify.** Reconstruct request paths, headers, bodies, or downloaded files; record keylog source, packet numbers, stream IDs, and hash of extracted objects. If 0-RTT or ECH keys are missing, explain the decryption limit instead of guessing.

## Guardrails

Treat keylogs as secrets; only decrypt authorized challenge captures. Do not use real user keylogs.

## Research basis

- Primary reference: https://www.rfc-editor.org/rfc/rfc9000 (QUIC transport) and https://www.rfc-editor.org/rfc/rfc9001 (TLS mapping)
- Secondary reference: https://wiki.wireshark.org/TLS and https://wiki.wireshark.org/QUIC
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:4_000_000] if path.is_file() else b""
labels = [b"CLIENT_HANDSHAKE_TRAFFIC_SECRET", b"SERVER_HANDSHAKE_TRAFFIC_SECRET", b"CLIENT_TRAFFIC_SECRET_0", b"SERVER_TRAFFIC_SECRET_0", b"EXPORTER_SECRET", b"quic", b"h3"]
hits = [label.decode() for label in labels if label.lower() in data.lower()]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "quic_or_keylog_signals:", hits)
print("pcap_magic:", data[:4].hex(), "suffix:", path.suffix)
print("next: tshark -r input -o tls.keylog_file:keys.log -Y quic -V")
```
