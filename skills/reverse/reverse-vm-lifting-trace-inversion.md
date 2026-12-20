---
id: reverse-vm-lifting-trace-inversion
name: Custom VM lifting and trace-guided inversion
description: "Lift custom stack/register VM bytecode, recover dispatch semantics, trace state transitions, and invert the validation equation."
category: reverse
triggers: ["custom vm", "bytecode", "virtual machine", "opcode", "dispatcher", "vm reverse", "stack machine", "handler table"]
tools: ["python3"]
optional_tools: ["ghidra", "rizin", "radare2", "gdb", "angr", "unicorn", "z3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 93
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, gap-reverse-custom-vm]
references: [skill:reverse-category-overview, skill:gap-reverse-custom-vm]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Custom VM lifting and trace-guided inversion

Use when a binary or script implements a custom VM (stack, register, or bytecode
interpreter) that validates input.

## Workflow

1. **Locate the VM boundary**: fetch/decode loop, dispatch table or indirect
   jump, bytecode pointer, virtual stack/registers, handler table, and final
   compare/check path.
2. **Recover instruction semantics**: map each handler to an IR operation
   (`push`, `load`, `xor`, `add`, `cmp`, `jmp`, `call`), extract immediates
   and bytecode from `.rodata`/blob; watch for variable-length encoding,
   endianness, and obfuscated handler addresses.
3. **Lift or emulate**: write a small Python/Unicorn emulator for the VM with
   hooks on memory/registers; validate it against real execution on a known
   input and capture the semantic trace.
4. **Invert**: for per-byte/state constraints, solve forward or invert
   operations (XOR/add/ROL) algebraically; for control-flow-dependent checks,
   encode path constraints in Z3 or use angr/concolic execution with hooks.
   If a skip/opaque predicate depends on input, enumerate the small branch
   space or use symbolic execution.
5. **Verify**: reimplemented VM or reconstructed input must pass the original
   binary/validator and print the success message/flag.

## Artifacts

Save recovered opcode table, bytecode disassembly, and the verification trace
(program counter, operands, final compare) as evidence. If lifting stalls,
pivot to dynamic tracing with GDB/Unicorn rather than guessing semantics.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["opcode", "dispatch", "jmp", "virtual", "vm", "handler", "bytecode", "switch", "pc", "sp"]
optional = ["ghidra", "rizin", "radare2", "gdb", "angr", "unicorn", "z3"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
