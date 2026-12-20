---
id: pwn-browser-sandbox-ipc-mojo-jit
name: Browser sandbox, Mojo IPC, and JIT exploitation
description: "Triage browser renderer/sandbox exploit chains involving V8/JavaScript JIT, WebAssembly, Mojo/IPC, shared memory, and OS sandbox escape; build and verify local browser exploitation primitives in an authorized lab."
category: pwn
triggers: ["browser sandbox", "mojo", "chromium ipc", "renderer exploit", "v8 jit", "sandbox escape", "shared memory", "partitionalloc", "browser exploit"]
tools: ["python3"]
optional_tools: ["python3", "gdb", "llvm-objdump", "rizin", "node", "d8", "chromium", "playwright"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 90
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, pwn-browser-v8-wasm-sandbox-escape]
references: [skill:pwn-category-overview, skill:pwn-browser-v8-wasm-sandbox-escape]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://chromium.googlesource.com/chromium/src/+/main/docs/security/"
source_license: "Reference-documentation"
---
# Browser sandbox, Mojo IPC, and JIT exploitation

Use for authorized local browser/CTF challenges (offline lab browser binaries or provided harnesses).

## Workflow

1. **Identify target and mitigations.** Record Chromium/Chrome/Firefox build, V8/JSC/SpiderMonkey version, pointer compression, sandbox type, site isolation, CFI/CET, ASLR, WebAssembly/JIT flags, and enabled Mojo interfaces. Locate symbol/debug packages or build ID; extract `.so`/binary with symbols if provided.
2. **Renderer exploitation.** For JIT/type-confusion bugs: craft a JS trigger, get `addrof`/`fakeobj` or arbitrary read/write, build a Wasm RWX or JIT-code pivot primitive, and validate under the lab build. Check pointer compression cages, wasm code pointers, and tier-up behavior.
3. **Sandbox/IPC primitive.** For browser process escape, inspect Mojo interfaces reachable from the renderer, message validation (bad handles/lengths/array bounds), shared memory/DataPipe lifetime, and broker file/process APIs. Determine whether renderer-to-browser or renderer-to-GPU/utility IPC gives a file write/read or process launch primitive.
4. **Build full chain safely.** Combine renderer R/W with IPC/OS sandbox escape to read a controlled file or launch a marker process in the lab. Bypass PartitionAlloc/ASLR via leaks and respect process isolation; avoid harming the host.
5. **Evidence.** Save browser version/build, reduced trigger, crash/ASAN trace or register state, IPC message trace, primitives, and proof of the controlled file/process action. Provide a deterministic local reproduction script/test page.

## Research basis

- Primary reference: https://chromium.googlesource.com/chromium/src/+/main/docs/security/ and https://v8.dev/docs
- Secondary reference: https://chromium.googlesource.com/chromium/src/+/main/mojo/README.md
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"v8", b"mojo", b"chromium", b"partitionalloc", b"wasm", b"ipc", b"renderer", b"sharedmemory"]
hits = [term.decode() for term in terms if term in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "browser_signals:", hits)
print("next: identify browser build/mitigations, map Mojo interfaces and JIT/Wasm primitives")
```
