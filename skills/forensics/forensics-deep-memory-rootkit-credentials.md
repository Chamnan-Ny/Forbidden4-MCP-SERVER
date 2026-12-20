---
id: forensics-deep-memory-rootkit-credentials
name: Deep memory forensics: rootkits, injection, and credentials
description: "Analyze memory dumps for process injection, kernel rootkits, hidden modules, credential material, network state, and hibernation/pagefile chains."
category: forensics
triggers: ["memory dump", "volatility", "volatility3", "rootkit", "process injection", "malfind", "lsass", "credentials", "pagefile", "hiberfil", "kernel module", "memory forensics"]
tools: ["python3"]
optional_tools: ["volatility3", "vol", "rekall", "strings", "binwalk", "gdb"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 91
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, gap-forensics-pagefile-hibernation]
references: [skill:forensics-category-overview, skill:gap-forensics-pagefile-hibernation]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/mukul975/Anthropic-Cybersecurity-Skills"
source_license: "Apache-2.0"
---
# Deep memory forensics: rootkits, injection, and credentials

Use for raw memory dumps, crash dumps, hibernation files, and pagefiles. Start
with symbol/banner identification, then establish process and kernel integrity.

## Workflow

1. **Prepare**: hash image, identify OS/build/banner and acquire matching
   Volatility3 symbols/profile; if symbols are missing, match kernel build or
   use available symbol packs. Work on a copy.
2. **Process/network baseline**: process tree, command lines, loaded modules,
   handles, network sockets, environment, parent/child anomalies. Compare
   loaded modules vs disk and look for unlinked/hidden processes.
3. **Injection/rootkit checks**: `malfind`, hollowing, RWX private memory,
   thread call stacks, `ldrmodules`, SSDT/IRP hooks, kernel modules vs known
   list, eBPF programs, hidden files/processes; carve injected PE/shellcode/
   scripts from VAD regions and strings.
4. **Credentials/secrets**: LSASS/minidump cache, SAM/hashdump, DPAPI keys,
   LSA secrets, browser key material, SSH keys, cloud/container tokens, and
   environment variables. Decrypt where keys are recovered; protect secrets in
   reporting.
5. **Persistence/timeline**: registry run keys/services/drivers, scheduled
   tasks, WMI, systemd/cron/init, tmpfs, bash history, open file descriptors;
   correlate process start with network/event artifacts.
6. **Hibernation/pagefile/crash dump**: carve strings and structures, locate
   kernel/user pages or keys, and combine with disk artifacts when available.

## Evidence

Reference PID/EPROCESS/offset, hash of carved artifact, and exact plugin/command
that produced each finding. Distinguish a carved flag from a decoy by checking
the process/command context and validation metadata.

## Research basis

- Source lead: https://github.com/mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["windows", "linux", "lsass", "lsasrv", "rootkit", "hidden", "process", "hiberfil", "pagefile", "vmlinux", "malware"]
optional = ["volatility3", "vol", "rekall", "strings", "binwalk", "gdb"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
