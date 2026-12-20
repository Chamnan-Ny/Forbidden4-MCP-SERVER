---
id: reverse-go-rust-macos-ios-binaries
name: Go, Rust, macOS, and iOS binary reversing
description: "Reverse Go/Rust stripped binaries and macOS/iOS Mach-O apps: recover symbols/metadata, runtime/ABI conventions, ObjC/Swift classes, entitlements, and anti-analysis."
category: reverse
triggers: ["golang", "go binary", "rust binary", "mach-o", "macos", "ios", "ipa", "objective-c", "swift", "fairplay", "entitlements", "pclntab"]
tools: ["python3"]
optional_tools: ["ghidra", "rizin", "radare2", "gdb", "lldb", "jtool2", "frida", "objection", "strings"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, ios-and-macos-reversing]
references: [skill:reverse-category-overview, skill:ios-and-macos-reversing]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Go, Rust, macOS, and iOS binary reversing

Use for stripped/modern-language and Apple-platform binaries where standard
ELF-oriented decompiler views are misleading.

## Workflow

1. **Identify binary/runtime/platform**: file format (ELF/PE/Mach-O/FAT),
   architecture, Go buildinfo/pclntab, Rust mangled symbols/panic strings,
   Swift/ObjC metadata, code signature/entitlements/provisioning, encryption
   state (`cryptid`/FairPlay), jailbreak/anti-debug checks.
2. **Recover symbols**: Go pclntab/function names/types via dedicated scripts
   or Ghidra plugins; Rust demangle/panic/type layout; Mach-O load commands,
   dyld chained fixups, ObjC class/method/selector tables, Swift demangled
   symbols/reflection metadata.
3. **Analyze runtime boundaries**: JNI/FFI/Objective-C bridging, dispatch/
   reflection, Swift protocols, async threads, keychain/entitlements, URL
   schemes, embedded configs/assets/frameworks; map validation flow.
4. **Dynamic analysis** in isolated device/emulator: Frida/objection hooks for
   class/method/function tracing, keychain/storage bypass, anti-debug/pinning
   only in lab, memory/string dumps at lifecycle points.
5. **Verify** reconstructed input/flag or patched behavior against unmodified
   target; record tooling/hooks/offsets as evidence.

## Guardrails

Do not analyze or bypass protections on third-party apps outside authorized
scope; never run untrusted mobile binaries on host.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["go build", "gopclntab", "rust", "mach-o", "cfbundle", "objective-c", "swift", "entitlements", "fairplay", "frida", "jni"]
optional = ["ghidra", "rizin", "radare2", "gdb", "lldb", "jtool2", "frida", "objection", "strings"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
