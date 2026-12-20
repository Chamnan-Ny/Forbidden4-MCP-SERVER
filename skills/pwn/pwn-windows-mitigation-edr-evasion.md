---
id: pwn-windows-mitigation-edr-evasion
name: Windows mitigations, kernel primitives, and EDR evasion
description: "Assess Windows binary/kernel mitigations and build authorized chains while tracking CFG/CET/ACG, token privileges, kernel IOCTL bugs, and EDR telemetry."
category: pwn
triggers: ["windows pwn", "pe", "cfg", "cet", "acg", "sehop", "token stealing", "edr", "amsi", "etw", "windows kernel", "ioctl"]
tools: ["python3"]
optional_tools: ["pelook", "windbg", "x64dbg", "ghidra", "frida", "mimikatz", "procmon"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, windows-and-macos-kernel-exploitation]
references: [skill:pwn-category-overview, skill:windows-and-macos-kernel-exploitation]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# Windows mitigations, kernel primitives, and EDR evasion

Use only in an authorized Windows lab/CTF environment. Separate userland
mitigation bypass from kernel privilege escalation and telemetry evasion.

## Workflow

1. **Inventory**: PE headers, imports, architecture, ASLR/DEP/CFG/XFG/ACG,
   CET shadow stack, SEHOP, heap guard, CFI/CFG, AppContainer/sandbox, signing,
   and installed security agents.
2. **Map the bug**: stack/heap corruption, UAF, type confusion, arbitrary
   read/write, IOCTL input length/overlap, or handle confusion. Prove the
   primitive with a crash/debugger trace.
3. **Choose the escalation route**: token privileges
   (`SeImpersonatePrivilege`, `SeAssignPrimaryTokenPrivilege`,
   `SeDebugPrivilege`), service/registry logon, UAC bypass, token stealing,
   or kernel object/callback corruption (`PsSetLoadImageNotifyRoutine`,
   callback arrays, pool overflow, driver IOCTL). For kernel ROP/CFG, identify
   acceptable call sites and stack pivot/return gadgets.
4. **Telemetry-aware execution**: enumerate userland hooks/ETW providers/AMSI;
   validate direct or indirect syscalls, call-stack spoofing, module
   unhooking options, and process injection/PPID spoofing in lab. Prefer
   minimal-touch techniques and verify the action with process/token output.
5. **Validation**: prove token/identity escalation with `whoami /priv` or a
   controlled file write/read. Do not claim EDR evasion without a defensive
   sensor or documented telemetry test.
6. **Guardrails**: no persistence/cleanup beyond the authorized lab; log every
   destructive action and restore the snapshot.

If the target is user-mode only, stop at userland primitives rather than
assuming kernel reachability.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["pe", "dll", "kernel32", "ntdll", "virtualprotect", "findwindow", "deviceiocontrol", "token", "lsass", "amsi", "etw"]
optional = ["pelook", "windbg", "x64dbg", "ghidra", "frida", "mimikatz", "procmon"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
