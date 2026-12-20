---
id: forensics-lolbas-lotl-detection
name: Windows LOLBAS/LOTL detection and command-line forensics
description: "Hunt living-off-the-land binaries and suspicious Windows command lines across EVTX, prefetch, Amcache, PowerShell logs, and timeline artifacts, decoding obfuscation and mapping ATT&CK."
category: forensics
triggers: ["lolbas", "lolbin", "living off the land", "living-off-the-land", "certutil", "bitsadmin", "mshta", "rundll32", "regsvr32", "wmic process", "msbuild", "squiblydoo", "defense evasion"]
tools: ["python3"]
optional_tools: ["python3", "evtx_dump", "EvtxECmd", "PECmd", "volatility3", "strings", "jq"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, challenge-windows-local-privilege-escalation-08b630]
references: [skill:forensics-category-overview, skill:challenge-windows-local-privilege-escalation-08b630]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://lolbas-project.github.io/"
source_license: "Reference-documentation"
---
# Windows LOLBAS/LOTL detection and command-line forensics

Use on Windows forensic artifacts (EVTX, prefetch, Amcache, PowerShell script blocks, EDR command lines, timeline exports) where a challenge hides attacker actions.

## Workflow

1. **Normalize evidence.** Extract command lines, parent/child process IDs, timestamps (UTC), user, integrity level, hashes, and network destinations from EVTX, prefetch, Amcache, SRUM, PowerShell logs, and memory process lists. Deduplicate and sort into a UTC timeline.
2. **Search LOLBAS patterns.** Look for signed binaries and arguments: `certutil -urlcache/-decode/-verifyctl`, `bitsadmin /transfer`, `mshta http`/`javascript:`, `rundll32 javascript:`/`url.dll`, `regsvr32 /i:http scrobj.dll`, `wmic process call create`, `msbuild` inline tasks, `installutil`, `regasm`, `powershell -enc/-nop/-w hidden`, `curl`/`certutil` downloads, `schtasks`, `sc`, `wscript`/`cscript`, `forfiles`, `xcopy`/`robocopy` staging.
3. **Decode obfuscation.** Base64/UTF-16 decode PowerShell `-EncodedCommand`, extract script blocks, deobfuscate string concatenation/chars, resolve environment variables and short paths, and identify LOLBAS abuse of legitimate functionality (T1218, T1105, T1059, T1027).
4. **Build execution chain.** Correlate process creation with prefetch execution counts, file writes, registry Run keys/scheduled tasks/services, DNS/network connections, and deleted file artifacts. Note timestamp anomalies/timestomping and missing logs.
5. **Evidence and ATT&CK mapping.** Quote exact command lines, process IDs, timestamps, hashes, and decoded payloads; map each step to ATT&CK technique IDs. Verify the flagged artifact is part of the real intrusion chain, not a legitimate admin script.

## Research basis

- Primary reference: https://lolbas-project.github.io/
- Secondary reference: https://attack.mitre.org/techniques/T1218/ and https://learn.microsoft.com/en-us/windows/security/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:4_000_000] if path.is_file() else b""
text = data.decode("utf-8", errors="ignore").lower()
terms = ["certutil", "bitsadmin", "mshta", "rundll32", "regsvr32", "wmic", "msbuild", "installutil", "powershell", "encodedcommand", "scrobj", "javascript:", "urlcache", "schtasks", "appdata\\local\\temp"]
hits = [term for term in terms if term in text]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "lolbas_hits:", hits)
print("next: extract exact command lines with process parent/child and UTC timestamps")
```
