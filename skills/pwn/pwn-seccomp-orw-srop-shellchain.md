---
id: pwn-seccomp-orw-srop-shellchain
name: Seccomp ORW, SROP, and syscall-gadget shellchain
description: "Build seccomp-safe open/read/write chains using ROP, SROP, syscall gadgets, or shellcode when execve is blocked."
category: pwn
triggers: ["seccomp", "orw", "open read write", "srop", "sigreturn", "syscall gadget", "shellcode", "bpf", "sandbox escape", "no execve"]
tools: ["python3"]
optional_tools: ["pwntools", "ROPgadget", "one_gadget", "seccomp-tools", "gdb"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, challenge-seccomp-0ff4f7]
references: [skill:pwn-category-overview, skill:challenge-seccomp-0ff4f7]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/BountyForge-xyz/pwn-skill"
source_license: "MIT"
---
# Seccomp ORW, SROP, and syscall-gadget shellchain

Use when a binary or service installs a seccomp filter or otherwise blocks
`execve`/`system` but still permits file read/write syscalls.

## Workflow

1. **Decode policy**: run `seccomp-tools dump`/parse BPF yourself; list allowed
   syscalls, argument checks, architecture checks, and errno/kill behavior.
2. **Choose primitive**:
   - open/read/write ROP (`pop rdi/rsi/rdx/rax; syscall; ret`) with path string
     in writable memory; handle 32/64-bit ABI and `openat`
   - SROP frame (`rt_sigreturn`) when syscall gadget and stack control exist;
     set registers via fake sigframe, return to syscall
   - shellcode if RWX/self-modifying memory exists; encode around seccomp
   - if only `read`/`write` allowed, reuse file descriptors or `sendfile/dup2`
3. **Verify constraints**: check gadget availability, stack alignment,
   null-byte/input restrictions, and seccomp arg comparisons; test exact policy
   locally in Docker/profile same as target.
4. **Build chain**: leak base/PIE → write path string into BSS/writable data →
   invoke open → read stdout FD/file descriptor → write contents to stdout;
   loop for full flag if partial reads.
5. **Test** against local enforcement and remote service; capture flag bytes.

## Guardrails

Use only target-provided sandbox; do not rely on host-only syscalls that the
filter blocks. Keep fallback chains for alternate openat/readv/writev gadgets.

## Research basis

- Source lead: https://github.com/BountyForge-xyz/pwn-skill (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["seccomp", "prctl", "syscall", "sigreturn", "open", "read", "write", "execve", "exit", "sandbox", "flag"]
optional = ["pwntools", "ROPgadget", "one_gadget", "seccomp-tools", "gdb"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
