---
id: reverse-managed-mobile-jit-deobfuscation
name: Managed, mobile, and JIT target deobfuscation
description: "Reverse .NET/Java/Kotlin/Android/iOS/Flutter/Unity/React Native targets with metadata recovery, hooking, and runtime tracing."
category: reverse
triggers: ["apk", "android", "ios", "ipa", "dotnet", ".net", "java", "kotlin", "flutter", "dart", "il2cpp", "unity", "hermes", "react native", "frida", "deobfuscation"]
tools: ["python3"]
optional_tools: ["jadx", "apktool", "frida", "objection", "ilspycmd", "dnspy", "ghidra", "rizin", "strings"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, reverse-managed-and-packed]
references: [skill:reverse-category-overview, skill:reverse-managed-and-packed]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/NoorQureshi/security-skills"
source_license: "MIT"
---
# Managed, mobile, and JIT target deobfuscation

Use for managed/JIT/mobile targets where metadata, runtime hooks, or native
bridges hide the actual validation logic.

## Workflow

1. **Identify runtime/build**: APK/IPA/managed PE/DEX/JAR/Flutter `libapp.so`/
   Unity `il2cpp`/React Native Hermes bundle; inspect manifests, native libs,
   embedded assets, and compiler/obfuscator markers.
2. **Extract metadata/strings**: use the right disassembler (jadx/apktool for
   Android; ILSpy/dnSpy for .NET; Ghidra/rizin for native `libapp`/libil2cpp;
   bundle string extraction for JS); map methods/classes to validation paths.
3. **Find dynamic boundaries**: JNI calls, reflection, dynamic loading, root/
   debugger checks, certificate pinning, and native crypto functions. Hook
   with Frida/objection or debugger; bypass checks only in the lab to observe
   real values.
4. **Recover check logic**: trace calls/returns and memory buffers; dump
   decrypted strings/assets at the right lifecycle point; devirtualize custom
   VMs or IL2CPP metadata where needed.
5. **Verify**: reconstructed input/flag or patched behavior must pass the
   unmodified validator on a clean run; record hook scripts and output.

## Guardrails

Do not publish or execute third-party malicious apps on the host; use isolated
emulators/containers. Keep consent/authorization scope explicit.

## Research basis

- Source lead: https://github.com/NoorQureshi/security-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["apk", "dex", "il2cpp", "unity", "flutter", "hermes", "frida", "jni", "mono", "clr", "dart", "javascript"]
optional = ["jadx", "apktool", "frida", "objection", "ilspycmd", "dnspy", "ghidra", "rizin", "strings"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
