---
id: pwn-fuzz-crash-to-primitive
name: Coverage-guided fuzzing and crash-to-primitive triage
description: "Turn a parser or service into a fuzzing target, deduplicate crashes, and classify them into exploitability primitives."
category: pwn
triggers: ["fuzzing", "afl", "libfuzzer", "crash triage", "asan", "coverage", "harness", "mutator"]
tools: ["python3"]
optional_tools: ["afl-fuzz", "afl-showmap", "honggfuzz", "gdb", "llvm-symbolizer", "asan"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, gap-pwn-browser-v8]
references: [skill:pwn-category-overview, skill:gap-pwn-browser-v8]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# Coverage-guided fuzzing and crash-to-primitive triage

Use when static analysis has not exposed the vulnerability or input handling is
complex. Fuzz locally against a sanitizer-instrumented harness.

## Workflow

1. **Build a harness** for the actual input format (file/stdin/argv/network
   packet) with the minimum linking needed. Prefer a persistent/forkserver
   harness and deterministic initialization.
2. **Seeds and dictionary**: collect valid sample inputs, derive boundary
   values, magic bytes, length fields, and comparison constants; enable
   comparison logging/redqueen/LAF-style mutation if available.
3. **Sanitizers**: compile with ASan/UBSan (plus MSan where applicable), keep
   a symbolized binary, and run a short smoke corpus before launching.
4. **Triage crashes**: deduplicate by top stack frames and fault access
   (read/write/PC); minimize with `afl-tmin` or equivalent; reproduce outside
   the fuzzer with a single input.
5. **Classify exploitability**: out-of-bounds read/write, NULL deref, stack
   overflow, use-after-free, integer overflow, assertion/abort. Map to the
   primitive needed for the exploit and verify register/memory state under GDB
   or crash triage tooling.
6. **Return to exploit path**: promote only a reproducible crash with a clear
   primitive; record the corpus path and crash hash as evidence.

## Minimum evidence

```text
harness: <command>
sanitizer: asan
crash_sha256: <hash>
fault: write at 0x... in parse_field
reproducer: <path>
next_primitive: heap overflow -> tcache/overwrite
```

Do not spend the whole budget fuzzing a deterministic parser that can be
solved faster by symbolic/decompiler analysis; pivot after a bounded campaign.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["argc", "argv", "read", "fread", "scanf", "recv", "parse", "input", "stdin", "file"]
optional = ["afl-fuzz", "afl-showmap", "honggfuzz", "gdb", "llvm-symbolizer", "asan"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
