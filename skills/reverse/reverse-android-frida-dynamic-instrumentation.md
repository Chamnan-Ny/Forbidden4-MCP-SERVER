---
id: reverse-android-frida-dynamic-instrumentation
name: Android dynamic instrumentation with Frida
description: "Instrument Android apps at runtime with Frida: enumerate classes/modules, hook Java/JNI/native crypto and checks, bypass root/SSL pinning, dump DEX or memory, and verify the real validation path."
category: reverse
triggers: ["frida", "frida-server", "android dynamic", "jni hook", "ssl pinning bypass", "dex dump", "mobile instrumentation", "objection", "frida hook"]
tools: ["python3"]
optional_tools: ["python3", "adb", "frida", "frida-ps", "objection", "jadx", "apktool", "gdb"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 90
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, gap-reverse-android-native]
references: [skill:reverse-category-overview, skill:gap-reverse-android-native]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://frida.re/docs/home/"
source_license: "Reference-documentation"
---
# Android dynamic instrumentation with Frida

Use on an authorized app/emulator or CTF APK with a rootable test device.

## Workflow

1. **Set up the runtime.** Match `frida-server` ABI/version to the device (`adb shell getprop ro.product.cpu.abi`), push/start it as root or use a gadget/repackaged app. Confirm with `frida-ps -U` and attach with `frida -U -f <package> -l hook.js --no-pause`.
2. **Enumerate targets.** List loaded modules (`Process.enumerateModules()`), Java classes (`Java.enumerateLoadedClasses()`), exported/native symbols, and JNI registration (`Java.use('...')` overloads). Use jadx to locate candidate validation classes/methods and native `System.loadLibrary` declarations.
3. **Hook logic and crypto.** Trace `Cipher`, `MessageDigest`, `SecretKeySpec`, `Mac`, Base64, JSON, network clients, and app-specific methods; log arguments, returns, and stack traces. For native code, use `Interceptor.attach(Module.findExportByName(...))` on `strcmp`/`memcmp`/`strncmp`, `Java_*` JNI exports, or module base + offset. Handle overloads explicitly and avoid recursion inside hooks.
4. **Bypass anti-analysis in the lab.** Hook common root/jailbreak/emulator/Frida checks, SSL pinning (`TrustManager`, `X509TrustManager`, OkHttp `CertificatePinner`), and integrity checks only as needed to reach the validation path. Prefer patching the check or hooking its caller and record both sides.
5. **Dump and verify.** Dump decrypted DEX/classes from memory (e.g., DexClassLoader/InMemoryDexClassLoader hooks or `frida-dexdump`), scan memory for markers/keys, and capture the input-to-result branch that actually accepts the flag. Verify by feeding a known-good value and observing the same success branch; record package, ABI, script, offsets, and stack trace.

## Guardrails

Only instrument apps you own or are authorized to test. Avoid attaching to real-user devices or bypassing real payment/security controls outside the challenge.

## Research basis

- Primary reference: https://frida.re/docs/home/ and https://frida.re/docs/javascript-api/
- Secondary reference: https://frida.re/docs/android/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
import shutil

print("helpers:", {name: bool(shutil.which(name)) for name in ["adb", "frida", "frida-ps", "objection", "jadx", "apktool"]})
print("workflow:", ["frida-ps -U", "frida -U -f <package> -l hook.js --no-pause", "Java.perform -> enumerateLoadedClasses -> hook overloads", "Interceptor.attach native/JNI", "verify real success branch"])
print("capture: package, class/method, args/ret, native offset, stack, memory dump hash")
```
