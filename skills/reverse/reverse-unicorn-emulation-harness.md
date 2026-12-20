---
id: reverse-unicorn-emulation-harness
name: Unicorn/QEMU emulation harness for RE
description: "Emulate target code with Unicorn or QEMU, hook memory/syscalls, snapshot state, and use emulation as an oracle for brute-force or key extraction."
category: reverse
triggers: ["unicorn", "qemu", "emulation", "emulator", "shellcode", "mmio", "snapshot", "fork oracle", "firmware emulation", "triton"]
tools: ["python3"]
optional_tools: ["python3", "qemu-system-x86_64", "qemu-arm", "qemu-mips", "unicorn", "qiling", "gdb"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, ctf-reverse-anti-analysis-techniques-bypasses-code-integrity-self-hashing]
references: [skill:reverse-category-overview, skill:ctf-reverse-anti-analysis-techniques-bypasses-code-integrity-self-hashing]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Unicorn/QEMU emulation harness for RE

Use when repeated execution, function isolation, firmware/foreign-architecture
code, or state snapshotting makes full-system/GDB runs too slow.

## Workflow

1. **Scope the emulation**: isolate the validator function or firmware entry;
   map code/data/BSS/stack and any MMIO/peripheral ranges. For full-system
   targets use QEMU with the matching kernel/rootfs and GDB stub.
2. **Initialize registers/arguments** from a real trace at a chosen breakpoint;
   stub imported calls (`strcmp`, `malloc`, `read`) or syscalls with observables.
3. **Hook selectively**: block/instruction hooks for dispatch/coverage,
   memory read/write hooks for input buffers and comparisons, invalid-memory
   hooks for MMIO/self-modifying pages. Prefer block hooks for speed.
4. **Snapshot/fork** at the point after input-independent initialization; copy
   context/memory and try candidate inputs or paths in parallel without
   restarting initialization.
5. **Use as an oracle**: test constraints, recover expected bytes from memory
   or trace comparisons, or brute-force small input spaces; validate final
   candidate against the real binary/available original runtime.
6. **Handle errors** (`UC_ERR_READ_UNMAPPED`, fetch faults, SMC) by mapping
   pages/reloading translated code rather than hiding the fault.

## Deliverable

A minimal emulator script with memory map, hook addresses, snapshot point, and
recovered validator result; include the concrete trace proving the final input.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["mmio", "ioctl", "uc_", "unicorn", "hook", "syscall", "main", "memcpy", "read", "input", "flag"]
optional = ["python3", "qemu-system-x86_64", "qemu-arm", "qemu-mips", "unicorn", "qiling", "gdb"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
