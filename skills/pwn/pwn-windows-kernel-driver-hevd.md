---
id: pwn-windows-kernel-driver-hevd
name: Windows kernel driver exploitation (HEVD-style)
description: "Reverse Windows driver IOCTLs, map vulnerable IRP handlers, and build local kernel exploits with KASLR/SMEP/SMAP/HVCI considerations and credential-stealing verification."
category: pwn
triggers: ["hevd", "windows kernel", "kernel driver", "driver exploit", "ioctl exploit", "token stealing", "smep", "smap", "hvci", "irp", "deviceiocontrol"]
tools: ["python3"]
optional_tools: ["python3", "gdb", "windbg", "objdump", "rizin", "radare2", "pahole"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 90
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, windows-and-macos-kernel-exploitation]
references: [skill:pwn-category-overview, skill:windows-and-macos-kernel-exploitation]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://learn.microsoft.com/en-us/windows-hardware/drivers/"
source_license: "Reference-documentation"
---
# Windows kernel driver exploitation (HEVD-style)

Use for authorized local Windows kernel driver challenges, driver dumps, or crash/exploit artifacts.

## Workflow

1. **Enumerate the device and IOCTLs.** Inspect the PE exports, driver entry, `DriverObject->MajorFunction` handlers, symbolic link/device names, and `DeviceIoControl` dispatch. Decode `CTL_CODE(DeviceType, Function, Method, Access)` constants and identify input/output buffer lengths and probe calls (`ProbeForRead/Write`).
2. **Classify the bug.** Map the handler to stack/heap overflow, arbitrary write (write-what-where via IOCTL), use-after-free, double fetch, integer overflow, or uninitialized pointer. Note pool tags, object sizes, and whether the input is captured to a kernel buffer.
3. **Bypass mitigations.** With KASLR, find a kernel pointer leak (driver object, `ntoskrnl` pointer, dispatch table) or use a relative/partial overwrite. With SMEP/SMAP, avoid direct user-shellcode jumps: use kernel ROP, stack pivot, or overwrite a data-only target (token, `PreviousMode`, `EPROCESS` fields). Account for SMEP/SMAP CR4 bits and KCFG/CET/HVCI where enabled.
4. **Build the primitive.** For a stack overflow, determine canary/cookie status, build a ROP chain using `ntoskrnl` gadgets, and restore stack/return cleanly. For arbitrary write, overwrite a process token pointer or `EPROCESS` token/credential fields using offsets found from symbols/version matching (e.g., `_EPROCESS.Token`, `ActiveProcessLinks`).
5. **Verify in lab.** Trigger from a low-privileged process, confirm `whoami` shows `nt authority\system` or read a protected marker, and record driver name, IOCTL code, offsets, and mitigation state. Use VM snapshots for crashes.

## Guardrails

Only test provided local VMs/drivers. Do not load unsigned drivers into production systems.

## Research basis

- Primary reference: https://learn.microsoft.com/en-us/windows-hardware/drivers/ and https://learn.microsoft.com/en-us/windows/security/hardware-security/kernel-mode-hardware-enforced-stack-protection
- Secondary reference: https://www.microsoft.com/en-us/security/blog/2017/03/27/detecting-and-mitigating-elevation-of-privilege-exploit-for-cve-2017-0005/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "pe_header:", data[:2] == b"MZ")
signals = [term.decode() for term in [b"DeviceIoControl", b"IOCTL", b"IRP", b"ntoskrnl", b"\\Device\\", b"\\DosDevices\\", b"ExAllocatePool", b"ProbeForRead", b"ProbeForWrite"] if term in data]
wide = []
for term in [b"D\x00e\x00v\x00i\x00c\x00e\x00", b"I\x00O\x00C\x00T\x00L\x00", b"\\\x00D\x00e\x00v\x00i\x00c\x00e\x00"]:
    if term in data:
        wide.append(term.replace(b"\x00", b"").decode(errors="replace"))
print("ascii_signals:", signals, "utf16_signals:", wide)
```
