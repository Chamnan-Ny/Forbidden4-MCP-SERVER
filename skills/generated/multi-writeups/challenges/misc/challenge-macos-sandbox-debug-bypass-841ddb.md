---
id: challenge-macos-sandbox-debug-bypass-841ddb
name: macOS Sandbox Debug & Bypass
description: Image from http://newosxbook.com/files/HITSB.pdf In the previous image it's possible to observe how the sandbox will be loaded when an application with the entitlement com.apple.security.app-sandbox is run. The compiler will link /usr/lib/libSystem.B.dylib to the binary. Then, libSystem.B will be calling other several functions until the xpc_pipe_routine sends the entitlements of the app to securityd. Securityd checks if the process should be quarantine inside the Sandbox, and if so, it will be quarentine.\ Finally, the sandbox will be activated will a call to sandbox_ms which will call mac_sy
category: misc
triggers: [macos sandbox debug bypass, general, unknown, macos, sandbox, debug, bypass]
tools: [file]
artifacts: [.pdf, .xml, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-15f75be8bd0a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# macOS Sandbox Debug & Bypass

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-15f75be8bd0a.json` (`TECH-FFBFF6A7DF6050BB`)
**Source validation:** `imported`

## When to use

- macOS Sandbox Debug & Bypass
- general
- Unknown

## Steps

### 1. Shellcodes

Note that even shellcodes in ARM64 needs to be linked in libSystem.dylib:

```bash
ld -o shell shell.o -macosx_version_min 13.0
ld: dynamic executables or dylibs must link with libSystem.dylib for architecture arm64
```

### 2. Entitlements

Note that even if some actions might be allowed by at he sandbox if an application has an specific entitlement, like in:

**Expected:** (when (entitlement "com.apple.security.network.client") (allow network-outbound (remote ip)) (allow mach-lookup (global-name "com.apple.airportd") (global-name "com.apple.cfnetwork.AuthBrokerAgent") (global-name "com.apple.cfnetwork.cfnetworkagent") [...]

### 3. Interpost `__mac_syscall` to prevent the Sandbox

{% code title="interpose.c" %}

```bash
DYLD_INSERT_LIBRARIES=./interpose.dylib ./sand

__mac_syscall invoked. Policy: Sandbox, Call: 2
__mac_syscall invoked. Policy: Sandbox, Call: 2
__mac_syscall invoked. Policy: Sandbox, Call: 0
Bypassing Sandbox initiation.
__mac_syscall invoked. Policy: Quarantine, Call: 87
__mac_syscall invoked. Policy: Sandbox, Call: 4
Sandbox Bypassed!
```

**Expected:** // gcc -dynamiclib interpose.c -o interpose.dylib #include #include // Forward Declaration int __mac_syscall(const char *_policyname, int _call, void *_arg); // Replacement function int my_mac_syscall(const char *_policyname, int _call, void *_arg) { printf("__mac_syscall invoked. Policy: %s, Call: %d\n", _policyname, _call); if (strcmp(_policyname, "Sandbox") == 0 && _call == 0) { printf("Bypassing Sandbox initiation.\n"); return 0; // pretend we did the job without actually calling __mac_sysca

### 4. Debug & bypass Sandbox with lldb

Let's compile an application that should be sandboxed: {% tabs %} {% tab title="sand.c" %} {% tab title="entitlements.xml" %} {% tab title="Info.plist" %} {% endtabs %} Then compile the app: {% code overflow="wrap" %} {% hint style="danger" %} The app will try to read the file ~/Desktop/del.txt, which the Sandbox won't allow.\ Create a file in there as once the Sandbox is bypassed, it will be able to read it: Let's debug the application to see when is the Sandbox loaded: {% hint style="warning"

```bash
#include 
int main() {
    system("cat ~/Desktop/del.txt");
}
```

### 5. Debug & bypass Sandbox with lldb (command 2)

Let's compile an application that should be sandboxed: {% tabs %} {% tab title="sand.c" %} {% tab title="entitlements.xml" %} {% tab title="Info.plist" %} {% endtabs %} Then compile the app: {% code overflow="wrap" %} {% hint style="danger" %} The app will try to read the file ~/Desktop/del.txt, which the Sandbox won't allow.\ Create a file in there as once the Sandbox is bypassed, it will be able to read it: Let's debug the application to see when is the Sandbox loaded: {% hint style="warning" Documented artifact: com.apple.security.app-sandbox

### 6. Debug & bypass Sandbox with lldb (command 3)

Let's compile an application that should be sandboxed: {% tabs %} {% tab title="sand.c" %} {% tab title="entitlements.xml" %} {% tab title="Info.plist" %} {% endtabs %} Then compile the app: {% code overflow="wrap" %} {% hint style="danger" %} The app will try to read the file ~/Desktop/del.txt, which the Sandbox won't allow.\ Create a file in there as once the Sandbox is bypassed, it will be able to read it: Let's debug the application to see when is the Sandbox loaded: {% hint style="warning" Documented artifact: CFBundleIdentifier xyz.hacktricks.sandbox CFBundleName Sandbox

## Placeholders to review

`DYLD_INSERT_LIBRARIES`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
