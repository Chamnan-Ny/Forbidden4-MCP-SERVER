---
id: forensics-smb3-kerberos-ipsec-decryption
name: SMB3, Kerberos, and IPsec traffic decryption
description: "Decrypt protected network captures using Kerberos keytabs/ccaches, SMB3 session keys, IPsec SAs/ESP keys, and TLS keylogs; reconstruct authenticated file transfers and RPC operations for authorized forensic analysis."
category: forensics
triggers: ["smb3", "smb encryption", "kerberos pcap", "ipsec", "esp", "ikev2", "keytab", "ccache", "netntlm", "decrypt pcap"]
tools: ["python3"]
optional_tools: ["python3", "tshark", "wireshark", "keytab", "impacket", "kinit", "openssl", "tcpdump"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, forensics-advanced-pcap-custom-protocol]
references: [skill:forensics-category-overview, skill:forensics-advanced-pcap-custom-protocol]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.rfc-editor.org/rfc/rfc4121"
source_license: "Reference-documentation"
---
# SMB3, Kerberos, and IPsec traffic decryption

Use on authorized forensic captures where challenge artifacts provide key material or a vulnerable key exchange.

## Workflow

1. **Inventory protected protocols.** Identify SMB2/3 (TCP 445, negotiate/session setup/tree connect/create/read/write, encryption/compression/signing transforms), Kerberos (UDP/TCP 88, AS-REQ/AS-REP/TGS-REQ/TGS-REP, encrypted parts, SPNEGO in LDAP/SMB), IPsec (IKEv1/2 UDP 500/4500, ESP/AH, NAT-T), and TLS. Note what keys/session secrets are supplied (keytab, ccache, NTLM hash, SMB session key, SA keys, TLS keylog).
2. **Derive session keys.** Kerberos: use keytab/ccache/password to derive `etype` keys, decrypt tickets/authenticators, and extract session keys/subkeys (RFC 3961/4120/4121). SMB3: derive the session key from NTLM/Kerberos authentication and per-session encryption/signing keys; configure Wireshark/tshark SMB2 decryption or implement AES-CCM/GCM + signing verification. IPsec: import IKE SA/ESP keys or derive from pre-shared key/PSK; configure ESP SA keys and cipher/integrity algorithms.
3. **Decrypt and dissect.** Use Wireshark/tshark protocol preferences or Python (pycryptodome/impacket) to decrypt PDUs, verify signatures/sequence numbers, reassemble SMB3 reads/writes and Kerberos tickets, and export transferred files/RPC calls with timestamps.
4. **Handle missing keys.** Search memory dumps, keytabs, configs, SAM/LSASS dumps, or logs for keys; exploit weak RC4/etype or NTLM downgrade only if present. If only encrypted metadata exists, report the exact missing key and derive what is provable.
5. **Evidence.** Record capture frame numbers, protocol, key source/derivation, decrypted operation (file path/hash, RPC call, ticket principal), and verification of signatures/integrity. Redact credentials in reports.

## Research basis

- Primary reference: https://www.rfc-editor.org/rfc/rfc4121 (Kerberos GSS-API) and https://www.rfc-editor.org/rfc/rfc4303 (IPsec ESP)
- Secondary reference: https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-smb2/ (SMB2/3)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:1_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"smb2", b"smb3", b"kerberos", b"ipsec", b"esp", b"ike", b"keytab", b"ccache", b"ntlmssp"]
hits = [term.decode() for term in terms if term in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "encrypted_protocol_signals:", hits)
print("next: identify key material (keytab/ccache/hash/SMB key/SA/TLS keylog) and configure protocol dissection")
```
