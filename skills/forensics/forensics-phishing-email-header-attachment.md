---
id: forensics-phishing-email-header-attachment
name: Phishing email header, authentication, and attachment triage
description: "Analyze .eml/.msg/PST messages for sender spoofing, SPF/DKIM/DMARC results, routing anomalies, malicious URLs/attachments, and credential-harvesting intent."
category: forensics
triggers: ["phishing", "email header", "eml", "msg", "spf", "dkim", "dmarc", "arc", "bec", "attachment analysis", "email forensics"]
tools: ["python3"]
optional_tools: ["python3", "strings", "olevba", "tshark", "openssl", "dig"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, email-forensics-pst-pff-parsing-headers-and-attachments]
references: [skill:forensics-category-overview, skill:email-forensics-pst-pff-parsing-headers-and-attachments]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/D4rkDr4gon/security-agent-skills"
source_license: "Apache-2.0"
---
# Phishing email header, authentication, and attachment triage

Use for supplied email messages, mailbox exports, or phishing artifacts in an
authorized investigation.

## Workflow

1. **Parse safely as data**: extract headers, body (plain/HTML), MIME tree,
   attachments (with hashes), URLs, and Received chain; do not fetch remote
   content or render active HTML without sandboxing.
2. **Authentication**: analyze SPF (`Return-Path`/`Received-SPF`), DKIM
   (selector/domain/body vs header canonicalization), DMARC alignment, ARC,
   and Authentication-Results; distinguish `fail`/`softfail`/`none` and
   lookalike/compromised legitimate domains.
3. **Routing and identity**: inspect Received hops, HELO/from mismatch,
   Reply-To/Return-Path discrepancies, display-name spoofing, thread hijacking,
   urgency/payment/credential themes, and prior conversation context.
4. **Links/attachments**: decode obfuscated URLs, check redirect chains and
   credential-harvesting forms in a sandbox, classify attachment types, analyze
   macros/archives/HTML smuggling/QR codes, hash and scan with YARA/capa.
5. **Report**: spoofability verdict, evidence per header/auth result, URL/
   attachment behavior, targeted vs bulk classification, and recommended
   containment.

## Guardrails

Never open attachments on the host or visit attacker URLs from the server;
use the isolated lab/proxy and redact unrelated PII/credentials.

## Research basis

- Source lead: https://github.com/D4rkDr4gon/security-agent-skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["received:", "from:", "subject:", "spf", "dkim", "dmarc", "authentication-results", "content-type", "attachment", "url", "href"]
optional = ["python3", "strings", "olevba", "tshark", "openssl", "dig"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
