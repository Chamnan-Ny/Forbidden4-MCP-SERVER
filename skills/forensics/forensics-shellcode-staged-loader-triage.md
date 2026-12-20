---
id: forensics-shellcode-staged-loader-triage
name: Shellcode, stager, and staged-loader triage
description: "Decode raw shellcode and staged loaders, identify API hashing/PEB walking, extract next-stage payloads, and map behavior safely."
category: forensics
triggers: ["shellcode", "stager", "staged loader", "peb walk", "api hash", "reflective loading", "xor shellcode", "metasploit", "cobalt strike", "loader"]
tools: ["python3"]
optional_tools: ["python3", "capstone", "unicorn", "capa", "yara", "gdb", "strings", "scdbg"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, gap-forensics-python-pyc-staged-loader]
references: [skill:forensics-category-overview, skill:gap-forensics-python-pyc-staged-loader]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Shellcode, stager, and staged-loader triage

Use for raw bytes, hex/base64 blobs, or loaders that decode/execute a next
stage in memory.

## Workflow

1. **Extract raw bytes** from hex-escape, C array, base64, or file format;
   identify architecture/endianness, entropy, embedded PE/ELF strings, and
   simple obfuscation (single/multi-byte XOR via key search/known-plaintext).
2. **Disassemble and emulate**: capstone/objdump or Unicorn/scdbg on an isolated
   buffer; hook memory writes/API resolution/calls; map PEB/LDR traversal,
   API hashing (hash algorithm/seed recovery), and position-independent code.
3. **Recover next stage**: identify decoder loops, compressed/encrypted payload
   blobs, reflective loader metadata, and configuration; dump decrypted stage
   with offsets/hashes; pivot to malware static/dynamic triage.
4. **Map capabilities**: process injection/hollowing, AMSI/ETW bypass, token
   manipulation, persistence, C2 protocol, anti-debug; cross-check with capa/
   YARA patterns and don't trust API resolution alone.
5. **Verify** by emulating/executing only in an isolated sandbox and comparing
   observed actions with static predictions.

## Guardrails

Never run shellcode on the host; use Unicorn or an isolated VM with network
isolation and capture every decoded stage as evidence.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["\\xfc", "shellcode", "virtualalloc", "loadlibrary", "getprocaddress", "peb", "fs:", "0x60", "xor", "base64", "stager", "payload"]
optional = ["python3", "capstone", "unicorn", "capa", "yara", "gdb", "strings", "scdbg"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
