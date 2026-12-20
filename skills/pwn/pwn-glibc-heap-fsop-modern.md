---
id: pwn-glibc-heap-fsop-modern
name: Modern glibc heap and FILE/FSOP chains
description: "Navigate modern glibc heap primitives, safe-linking, tcache/largebin/fastbin tricks, stdout leaks, FSOP vtables, wide data, and exit-handler targets."
category: pwn
triggers: ["heap", "tcache", "fastbin", "largebin", "unsorted bin", "fsop", "stdout", "_IO_list_all", "house of apple", "safe-linking", "exit handler"]
tools: ["python3"]
optional_tools: ["checksec", "readelf", "gdb", "patchelf", "pwntools", "ROPgadget"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 93
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, gap-pwn-heap-tcache]
references: [skill:pwn-category-overview, skill:gap-pwn-heap-tcache]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Modern glibc heap and FILE/FSOP chains

Use when the target has create/edit/delete/free operations or heap corruption.
The chain must match the **actual glibc version and its hardening state**.

## Workflow

1. **Identify the allocator environment**: libc version (local `ldd`, leak, or
   runtime string), tcache/fastbin presence, safe-linking, tcache key, tunables,
   and available libc gadgets/symbols.
2. **Find the primitive**: UAF, double-free, overlap, off-by-one/null overflow,
   OOB index, or signed-size bug. Map allocation sizes to bin classes and build
   a deterministic heap feng shui.
3. **Model first**: use `pwn_heap_sim` to test allocation/free order and
   `pwn_heap_replay` to confirm real chunk adjacency/deltas. Keep exact chunk
   sizes in notes.
4. **Choose the ladder**:
   - leak libc/heap (unsorted/fastbin/tcache metadata, stdout, FILE leak)
   - arbitrary write / allocation at target (tcache poisoning with
     `target ^ (chunk_addr >> 12)` when safe-linking is active; double-free key
     handling; fastbin dup; largebin/unsorted attack)
   - control target: `__free_hook`/`__malloc_hook` only if present on that
     glibc, else FSOP (`_IO_list_all`, `_IO_2_1_stdout_`, wide data, house of
     apple/emma/kiwi/cat variants), exit handlers, TLS destructors, or
     `setcontext`/ROP/ORW.
5. **Validate locally**: prove leak value, prove write target changes readable
   memory, then trigger execution and capture output/flag.
6. **Adapt**: if a house technique depends on libc layout, recompute offsets
   from the challenge libc. Do not copy a technique's offsets blindly.

## Failure checks

If heap behavior differs, check chunk size alignment, tcache count/full bins,
safe-linking decoding, `MALLOC_CHECK_`, and whether the service forks. Re-run
`pwn_heap_replay` before changing the exploit shape.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["malloc", "free", "calloc", "realloc", "tcache", "stdout", "puts", "read", "write", "alloc", "edit", "delete"]
optional = ["checksec", "readelf", "gdb", "patchelf", "pwntools", "ROPgadget"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
