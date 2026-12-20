---
id: reverse-ios-macho-objc-swift-analysis
name: iOS Mach-O, Objective-C, and Swift reversing
description: "Analyze IPA/Mach-O/fat binaries, entitlements, dyld caches, Objective-C selectors and Swift metadata, locate validation logic, and verify with dynamic instrumentation on authorized test devices."
category: reverse
triggers: ["ios", "ipa", "mach-o", "macho", "objc", "objective-c", "swift reversing", "dyld", "entitlements", "xcrun"]
tools: ["python3"]
optional_tools: ["python3", "unzip", "otool", "nm", "strings", "jtool2", "class-dump", "swift-demangle", "frida", "lldb", "radare2", "rizin"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 90
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, ios-and-macos-reversing]
references: [skill:reverse-category-overview, skill:ios-and-macos-reversing]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://developer.apple.com/documentation/"
source_license: "Reference-documentation"
---
# iOS Mach-O, Objective-C, and Swift reversing

Use for an authorized IPA, Mach-O binary, dynamic library, or dyld shared-cache extract.

## Workflow

1. **Unpack the IPA and inspect metadata.** Unzip the `.ipa`, read `Info.plist` (bundle ID, minimum OS, URL schemes, ATS exceptions), embedded provisioning profile, entitlements (`codesign -d --entitlements :-`), frameworks, and extension targets. `file` the main binary to find thin/fat Mach-O and CPU slices.
2. **Parse Mach-O.** Read load commands (`otool -l`/`llvm-objdump --macho --private-headers`): `LC_ENCRYPTION_INFO_64` cryptid (App Store FairPlay encrypted), `LC_MAIN`, `LC_LOAD_DYLIB`, `LC_RPATH`, section layout (`__TEXT`, `__DATA`, `__cstring`, `__objc_methname`, `__swift5_*`). Slice fat binaries with `lipo` or pick arm64 offsets.
3. **Recover classes and symbols.** For Objective-C inspect `__objc_classlist`, `__objc_methname`, `__objc_selrefs`, and class-dump output; map selectors like `application:didFinishLaunchingWithOptions:` and validation methods. For Swift use `swift-demangle`/`nm`, Swift metadata sections, and string/type descriptors; strip/rebuild symbols when stripped. Cross-reference login/check/flag-like strings with xrefs in Ghidra/rizin.
4. **Dynamic validation if allowed.** On a jailbroken/test device or simulator, use Frida ObjC/Swift bridges (`ObjC.classes`, `Interceptor.attach`, method replacement) or LLDB to inspect arguments/returns, bypass jailbreak/debugger checks, and dump decrypted memory for FairPlay binaries. For keychain/UserDefaults/plist artifacts, inspect stored values and app group containers.
5. **Verify.** Show the actual comparison/decision path or recover the secret from strings/state, then validate against the app's success path. Record slice, offset, selector/symbol, entropy/encryption status, and dynamic proof.

## Research basis

- Primary reference: https://developer.apple.com/documentation/ (Apple developer documentation)
- Secondary reference: https://llvm.org/docs/ (Mach-O/LLVM object tools) and https://frida.re/docs/ios/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
magics = {bytes.fromhex("cffaedfe"): "mach-o_64_le", bytes.fromhex("feedfacf"): "mach-o_64_be", bytes.fromhex("cefaedfe"): "mach-o_32_le", bytes.fromhex("feedface"): "mach-o_32_be", bytes.fromhex("cafebabe"): "fat_big", bytes.fromhex("bebafeca"): "fat_little"}
hits = [name for magic, name in magics.items() if magic in data[:4096] or magic in data[:100000]]
marks = [term.decode() for term in [b"__objc_methname", b"__objc_classlist", b"__swift5_", b"LC_ENCRYPTION_INFO", b"keychain", b"UserDefaults", b"jailbreak"] if term in data]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "macho_magics:", hits, "ios_signals:", marks)
print("next: unzip ipa, inspect Info.plist/entitlements, parse load commands, objc/swift metadata, xrefs")
```
