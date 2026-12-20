---
id: pwn-format-string-arbitrary-write
name: Format-string disclosure and arbitrary-write exploitation
description: "Automate format-string offset discovery, pointer leaks, arbitrary writes, GOT/hook/long-write targets, and staged RCE/shellchains."
category: pwn
triggers: ["format string", "fmtstr", "%p", "%n", "got overwrite", "arbitrary write", "pwntools fmtstr", "printf vuln"]
tools: ["python3"]
optional_tools: ["gdb", "pwntools", "checksec", "readelf", "ROPgadget"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, gap-pwn-format-string]
references: [skill:pwn-category-overview, skill:gap-pwn-format-string]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/BountyForge-xyz/pwn-skill"
source_license: "MIT"
---
# Format-string disclosure and arbitrary-write exploitation

Use when user input is passed to a printf-family function as the format string
or header/stack layout can be influenced.

## Workflow

1. **Establish offset and indexing**: discover which positional arguments map
   to input bytes on the stack (`%p` sweep, marker pattern), determine ABI
   alignment/register save area, and whether input lives on stack or heap.
2. **Leak addresses**: use `%s`/`%p` chained pointers to disclose PIE/libc/
   stack/canary values; verify leaked pointer against known offset by reading
   process maps in GDB. Stay within argument count/readability constraints.
3. **Build arbitrary write**: use `%n`/`%hn`/`%hhn` with positional arguments
   (or stacked pointer payload) to write GOT/function pointer/return address/
   hook; split writes to 2-byte chunks, account for byte count and width, and
   handle count rollover with pwntools `fmtstr_payload`.
4. **Target selection**: partial overwrite to win function, GOT overwrite to
   system/printf/one_gadget, ret2libc via stack/FILE/hook, or `exit` handlers;
   account for Full RELRO/ASLR/PIE and choose readable/writable target.
5. **Validate locally** with exact libc/binary, then adapt remote timing/
   newline/argument positioning; capture output proving code execution/flag.

## Guardrails

Test in sandbox first; avoid dumping unrelated process memory or destabilizing
the service before final proof.

## Research basis

- Source lead: https://github.com/BountyForge-xyz/pwn-skill (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["printf", "sprintf", "snprintf", "fprintf", "puts", "system", "malloc", "free", "read", "win", "flag"]
optional = ["gdb", "pwntools", "checksec", "readelf", "ROPgadget"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
