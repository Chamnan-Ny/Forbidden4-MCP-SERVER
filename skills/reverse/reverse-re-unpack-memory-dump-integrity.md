---
id: reverse-re-unpack-memory-dump-integrity
name: Unpacking memory dumps and verifying reconstructed binaries
description: "Dump/unpack a protected or runtime-generated binary, rebuild headers/sections/imports, and verify the reconstructed artifact before semantic analysis."
category: reverse
triggers: ["memory dump", "unpack", "oep", "dump memory", "reconstruct pe", "reconstruct elf", "unpacked binary", "runtime dump", "integrity"]
tools: ["python3"]
optional_tools: ["ghidra", "rizin", "gdb", "upx", "strings", "objdump", "pefile"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, picoctf-2022-unpackme-upx-unpacking]
references: [skill:reverse-category-overview, skill:picoctf-2022-unpackme-upx-unpacking]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/Cristallin2006/DSH-CTF-Mode"
source_license: "MIT"
---
# Unpacking memory dumps and verifying reconstructed binaries

Use after a packer/loader/unpacking stub is identified or a live process exposes
the real logic in memory. Preserve both original and dumped artifacts.

## Workflow

1. **Capture the right state**: stop after the unpacking/decryption stage and
   before anti-dump cleanup; record module base, memory regions, protections,
   entry point, registers, and dump method (debugger plugin/memory read).
2. **Reconstruct the image**: copy mapped regions into a valid file layout,
   repair section raw/virtual sizes, entry point, imports/IAT, relocations, TLS,
   resources, and overlay. For ELF/Mach-O rebuild corresponding headers/segments
   or fix permissions.
3. **Verify integrity before reversing**:
   - compare mapped bytes with reconstructed file bytes section-by-section
   - verify imports resolve and relocations are sane
   - run a static loader/decompiler check (Ghidra/rizin/objdump)
   - if safe in the lab, execute the dump under the same OS/runtime and compare
     observable behavior with the original protected sample
4. **Handle failures**: if decompiler shows garbage, check memory alignment,
   image base vs preferred base, page boundaries, missing sections, encrypted
   regions, or that unpacking completed. Re-dump at a better lifecycle point.
5. **Document provenance**: original hash, dump hash, base address, OEP/RVA,
   patches applied, and validation output. Only reverse the verified dump.

## Guardrails

Run unpacked samples only in the isolated sandbox; never execute unknown dumps
on the host. If the dump is incomplete, mark it unverified instead of analyzing
a corrupted image.

## Research basis

- Source lead: https://github.com/Cristallin2006/DSH-CTF-Mode (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["upx", "virtualprotect", "mprotect", "oep", "dump", "packed", "entropy", "section", "import", "unpack"]
optional = ["ghidra", "rizin", "gdb", "upx", "strings", "objdump", "pefile"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
