---
id: gap-forensics-registry-evtx
name: Registry and EVTX triage
description: Scan Windows registry hives and event logs for execution, persistence, and flag strings.
category: forensics
triggers: [registry, evtx, windows event log, prefetch, persistence]
tools: [file, strings, grep, binwalk]
artifacts: [.evtx, .dat, .hiv, .reg]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-sysmon-df8452]
references: [skill:forensics-category-overview, skill:challenge-sysmon-df8452]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Registry / EVTX

## Steps

### 1. Identify Windows artifacts

```bash
file "{attachment}"
strings -a -n 4 "{attachment}" | grep -aiE 'flag|powershell|cmd.exe|run\\|services|sysmon|eventid' | head -120
```

### 2. Carve embedded streams

```bash
binwalk "{attachment}" 2>/dev/null | head -60
grep -aoE 'flag\{[^}]+\}' "{attachment}" 2>/dev/null | head -20
```

## Expected

A registry value, event-log message, persistence entry, or the flag.
