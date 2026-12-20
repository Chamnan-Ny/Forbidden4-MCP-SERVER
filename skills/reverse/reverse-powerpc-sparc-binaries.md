---
id: reverse-powerpc-sparc-binaries
name: PowerPC, SPARC, and big-endian binary reversing
description: "Reverse PowerPC/PowerPC64, SPARC/SPARC64, and other big-endian binaries: identify ABI/ELF flags, disassemble with register/stack conventions, emulate or cross-debug, and reconstruct validation logic."
category: reverse
triggers: ["powerpc", "ppc", "ppc64", "sparc", "sparc64", "big endian", "big-endian", "mips big endian", "s390", "elf abi"]
tools: ["python3"]
optional_tools: ["python3", "rizin", "radare2", "objdump", "readelf", "gdb", "qemu-ppc", "qemu-ppc64", "qemu-sparc", "qemu-sparc64", "angr", "unicorn"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, reverse-binary-diff-patch-to-exploit]
references: [skill:reverse-category-overview, skill:reverse-binary-diff-patch-to-exploit]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://llvm.org/docs/"
source_license: "Reference-documentation"
---
# PowerPC, SPARC, and big-endian binary reversing

Use for non-x86 big-endian ELF binaries or firmware blobs in authorized CTF challenges.

## Workflow

1. **Identify architecture and ABI.** Use `readelf -h -A -l -s`/`file` to distinguish PowerPC/PPC64 (big/little endian, ELFv1/ELFv2), SPARC/SPARC64, MIPS big-endian, s390x, and endianness. Record entry point, PIE/NX/RELRO, dynamic loader, ABI (SysV/ELFv1 TOC, register windows on SPARC, branch delay slots on MIPS).
2. **Set up disassembly and emulation.** Use rizin/radare2 or objdump with the correct architecture, or Ghidra with matching language. For dynamic validation, run under qemu-user with the right loader/sysroot; if unavailable, emulate selected functions with Unicorn/angr and map stack/ABI correctly.
3. **Understand ABI quirks.** PowerPC uses LR/CTR/CR, r13 TOC on some ABIs, and parameter registers r3-r10; SPARC uses `%o0-%o5`/register windows and delay slots; MIPS big-endian uses `$a0-$a3` and delay slots. Watch 32/64-bit sign extension and stack alignment.
4. **Reverse validation logic.** Trace input parsing, comparisons, table lookups, and crypto transforms; recover constants/strings; write a Python model of the checker and verify with controlled inputs. For self-modifying or packed code, dump memory at the OEP via qemu/gdb or emulator.
5. **Evidence.** Record architecture/ABI, entry/OEP, key functions/addresses, recovered algorithm, and verification output. Provide a cross-architecture runnable solution only in the lab.

## Research basis

- Primary reference: https://llvm.org/docs/ (LLVM object formats and targets)
- Secondary reference: https://www.ibm.com/docs/en/aix/7.3.1 (PowerPC instruction set) and https://docs.oracle.com/cd/E53394_01/html/E54813/ (SPARC architecture)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path
import struct

path = Path(r"{attachment}")
data = path.read_bytes()[:4096] if path.is_file() else b""
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "magic:", data[:4].hex())
if data[:4] == b"\x7fELF" and len(data) >= 20:
    endian = "<" if data[5] == 1 else ">"
    e_machine = struct.unpack(endian + "H", data[18:20])[0]
    print("elf_endian:", "little" if data[5] == 1 else "big", "e_machine:", e_machine)
print("hint: PPC=20/21, SPARC=2/43, MIPS=8, s390=22; choose matching rizin/qemu target")
```
