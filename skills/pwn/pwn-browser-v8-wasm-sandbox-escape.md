---
id: pwn-browser-v8-wasm-sandbox-escape
name: Browser engine and WASM exploitation chain
description: "Approach V8/JIT/WASM memory corruption and browser sandbox escape challenges with staged primitives, addrof/fakeobj, and mitigation-aware iteration."
category: pwn
triggers: ["v8", "javascript engine", "wasm", "jit", "type confusion", "browser pwn", "renderer", "sandbox escape", "addrof", "fakeobj"]
tools: ["python3"]
optional_tools: ["d8", "gdb", "fuzzilli", "node", "qemu-system-x86_64"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, browser-v8-exploitation-type-confusion-to-rce]
references: [skill:pwn-category-overview, skill:browser-v8-exploitation-type-confusion-to-rce]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# Browser engine and WASM exploitation chain

Use for V8/JavaScript engine, custom JIT, or WASM memory-corruption challenges.
These targets usually need a **staged chain**: bug -> relative read/write ->
addrof/fakeobj -> arbitrary read/write -> code execution/sandbox escape.

## Workflow

1. **Map build and mitigations**: engine version, pointer compression/sandbox,
   WASM enabled, JIT tier, heap layout, and available debug/tracing shells.
2. **Identify the bug class**: type confusion/map transition, OOB array length,
   hole/optimization bug, JIT bounds-check elimination, WASM memory/table bug,
   or GC/UAF. Reduce to a minimal JS reproducer that changes deterministic
   state (array length, corrupted object, leaked pointer).
3. **Build primitives incrementally**: prove `addrof`/`fakeobj`, then arbitrary
   read/write, using object layout knowledge specific to the build. Validate
   every pointer with a known sentinel or crash trace.
4. **Code execution**: overwrite a code pointer, JIT/WASM RWX page, or
   instance jump table; account for pointer compression/sandbox. In a browser
   CTF, distinguish renderer RCE from browser sandbox escape.
5. **Iterate with instrumentation**: use debugger/tracing hooks, deterministic
   allocator/GC setup, and crash triage; prove the final primitive with a
   controlled command/file read.

## Evidence

Capture the exact engine build string, minimal reproducer, object addresses,
and the stage that succeeded. If only a crash is available, return to fuzzing
or diffing rather than claiming control.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["v8", "wasm", "jit", "arraybuffer", "dataview", "addrof", "fakeobj", "wasmrwx", "sandbox", "chrome"]
optional = ["d8", "gdb", "fuzzilli", "node", "qemu-system-x86_64"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
