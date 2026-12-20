---
id: forensics-anti-forensics-timestomp-dfir
name: Anti-forensics detection and defensible timeline reconstruction
description: "Detect timestomping, log gaps, deleted records, shadow-copy tampering, and alternate data streams while building a defensible multi-artifact timeline."
category: forensics
triggers: ["timestomp", "anti-forensics", "usn journal", "mft", "shadow copy", "vss", "prefetch", "amcache", "event log", "log tampering", "deleted records", "slack space"]
tools: ["python3"]
optional_tools: ["fls", "icat", "evtx_dump", "regripper", "tshark", "strings", "python3", "zeek"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, cloudtrail-reconstruct-an-attacker-session-from-a-cold-event-dump]
references: [skill:forensics-category-overview, skill:cloudtrail-reconstruct-an-attacker-session-from-a-cold-event-dump]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/mukul975/Anthropic-Cybersecurity-Skills"
source_license: "Apache-2.0"
---
# Anti-forensics detection and defensible timeline reconstruction

Use when timestamps, logs, or deleted data look manipulated or incomplete.
Never trust a single timestamp source.

## Workflow

1. **Compare independent timestamp sources**: filesystem `$MFT`/inode times,
   `$J` USN journal, directory indexes, event logs, prefetch/amcache/shimcache,
   SRUM, browser history, shellbags, journald/syslog, VSS/shadow copies.
2. **Detect manipulation**: timestomping (birth time newer than change/write,
   duplicate/suspicious timestamps, `$STANDARD_INFORMATION` vs `$FILE_NAME`
   mismatch), log clearing/gaps, deleted records, alternate data streams,
   slack space, hibernate/pagefile remnants, disabled auditing, VSS deletion.
3. **Recover evidence**: parse residual records, journal transactions, old
   shadow copies/snapshots, unallocated/slack space, and backup/hive
   transactions. Cross-check file content hash against known artifacts.
4. **Build timeline** in UTC with source precedence and conflicts marked; do
   not silently discard inconsistent times. Compute causal ordering only when
   supported by multiple sources.
5. **Attribution**: link process execution, logon, network session, and file
   operation events to users/accounts and hosts; verify with host/cloud logs.

## Evidence

For every recovered event record source, offset/record ID, timestamp, and
confidence. Explicitly label assumptions, clock skew, and gaps in collection.

## Research basis

- Source lead: https://github.com/mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["mft", "usn", "vss", "evtx", "prefetch", "amcache", "lnk", "registry", "timestomp", "journal", "shadow"]
optional = ["fls", "icat", "evtx_dump", "regripper", "tshark", "strings", "python3", "zeek"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
