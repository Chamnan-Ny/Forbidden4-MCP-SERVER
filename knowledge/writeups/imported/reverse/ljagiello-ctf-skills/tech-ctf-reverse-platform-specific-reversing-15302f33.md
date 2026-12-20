# CTF Reverse - Platform-Specific Reversing - Il2CppDumper for Unity IL2CPP Metadata Recovery (SECCON 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3ABA2E6E06FB7FDC`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/platforms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/platforms.md
> License: see source
> Validation: unverified
> Verification: imported
> Category: reverse

**Category:** `reverse`
**Subcategory:** `decompilation`
**Platform:** ctf-skills
**Difficulty:** 

## Description

# CTF Reverse - Platform-Specific Reversing

macOS/iOS, embedded/IoT firmware, kernel driver, automotive, and game engine reverse engineering.

## Table of Contents
- macOS / iOS Reversing
 - Mach-O Binary Format
 - Code Signing & Entitlements
 - Objective-C Runtime RE
 - Swift Binary Reversing
 - iOS App Analysis
 - dyld / Dynamic Linking
- Embedded / IoT Firmware RE
 - Firmware Extraction
 - Firmware Unpacking
 - Architecture-Specific Notes
 - RTOS Analysis
- Kernel Driver Reversing
 - Linux Kernel Modules
 - eBPF Programs
 - Windows Kernel Drivers
- Game Engine Reversing
 - Unreal Engine
 - Unity (Beyond IL2CPP)
 - Anti-Cheat Analysis
 - Lua-Scripted Games
- Automotive / CAN Bus RE
- RISC-V QEMU Execution with GLIBC Symbol Version Patching (Pwn2Win 2018)
- APK Certificate SHA-256 as AES Key (ASIS Finals 2018)
- Moxie ISA Custom Opcode Discovery (SECCON 2018)
- Unity APK Assembly-CSharp.dll Runtime Patch (SECCON 2018)
- Il2CppDumper for Unity IL2CPP Metadata Recovery (SECCON 2018)

-

## Concept

# CTF Reverse - Platform-Specific Reversing

macOS/iOS, embedded/IoT firmware, kernel driver, automotive, and game engine reverse engineering.

## Table of Contents
- macOS / iOS Reversing
 - Mach-O Binary Format
 - Code Signing & Entitlements
 - Objective-C Runtime RE
 - Swift Binary Reversing
 - iOS App Analysis
 - dyld / Dynamic Linking
- Embedded / IoT Firmware RE
 - Firmware Extraction
 - Firmware Unpacking
 - Architecture-Specific Notes
 - RTOS Analysis
- Kernel Driver Reversing
 - Linux Kernel Modules
 - eBPF Programs
 - Windows Kernel Drivers
- Game Engine Reversing
 - Unreal Engine
 - Unity (Beyond IL2CPP)
 - Anti-Cheat Analysis
 - Lua-Scripted Games
- Automotive / CAN Bus RE
- RISC-V QEMU Execution with GLIBC Symbol Version Patching (Pwn2Win 2018)
- APK Certificate SHA-256 as AES Key (ASIS Finals 2018)
- Moxie ISA Custom Opcode Discovery (SECCON 2018)
- Unity APK Assembly-CShar

## Objective

Apply the documented RISC-V QEMU Execution with GLIBC Symbol Version Patching (Pwn2Win 2018) technique when a challenge shows the same pattern.

## Prerequisites

- Install: apt install gcc-arm-linux-gnueabihf gdb-multiarch

## Validation Notes

Converted from public write-up; not executed. https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/platforms.md

## Indicators

- CTF Reverse - Platform-Specific Reversing
- hardware
- s: Seed-key bypass: Reverse the key derivation algorithm from ECU firmware CAN message replay: Capture legitimate command, replay to unlock feature Firmware extraction from ECU via
- Automotive / CAN Bus RE
- Challenge binary targets a RISC-V Debian that isn't available natively. Extract the Debian libc6 and dynamic linker, then patch the binary's required GLIBC symbol version (e.g., GL
- RISC-V QEMU Execution with GLIBC Symbol Version Patching (Pwn2Win 2018)
- Android app derives its AES key from SHA-256(packageInfo.signatures[0].toByteArray()), truncated to 16 bytes. Because the signing cert is embedded in the APK, the key is recoverabl
- APK Certificate SHA-256 as AES Key (ASIS Finals 2018)
- Binary is compiled for Moxie (obscure CPU architecture). strings on the ELF reveals a help banner declaring custom opcodes SETRSEED (0x16) and GETRAND (0x17), with a non-standard x
- Moxie ISA Custom Opcode Discovery (SECCON 2018)
- Unity game ships compiled C# game logic in assets/bin/Data/Managed/Assembly-CSharp.dll. Decompile with dnSpy/ILSpy, modify the Update() or Start() methods (e.g., remove rotation an
- Unity APK Assembly-CSharp.dll Runtime Patch (SECCON 2018)
- Modern Unity games compile to IL2CPP (native code plus metadata) instead of shipping Assembly-CSharp.dll. Use Il2CppDumper against libil2cpp.so plus assets/bin/Data/Managed/Metadat
- Il2CppDumper for Unity IL2CPP Metadata Recovery (SECCON 2018)

## Tools

Python, file, objdump, python, strings

## Phases

### recon: Table of Contents

- macOS / iOS Reversing
 - Mach-O Binary Format
 - Code Signing & Entitlements
 - Objective-C Runtime RE
 - Swift Binary Reversing
 - iOS App Analysis
 - dyld / Dynamic Linking
- Embedded / IoT Firmware RE
 - Firmware Extraction
 - Firmware Unpacking
 - Architecture-Specific Notes
 - RTOS Analysis
- Kernel Driver Reversing
 - Linux Kernel Modules
 - eBPF Programs
 - Windows Kernel Drivers
- Game Engine Reversing
 - Unreal Engine
 - Unity (Beyond IL2CPP)
 - Anti-Cheat Analysis
 - Lua-Scripted Games
- Automotive / CAN Bus RE
- RISC-V QEMU Execution with GLIBC Symbol Version Patching (Pwn2Win 2018)
- APK Certificate SHA-256 as AES Key (ASIS Finals 2018)
- Moxie ISA Custom Opcode Discovery (SECCON 2018)
- Unity APK Assembly-CSharp.dll Runtime Patch (SECCON 2018)
- Il2CppDumper for Unity IL2CPP Metadata Recovery (SECCON 2018)

---

**Expected:** Produce the intermediate result or answer.

### exploitation: Mach-O Binary Format

**Key Mach-O concepts:**
- Load commands drive the dynamic linker (`dyld`)
- `LC_MAIN` → entry point (replaces `LC_UNIXTHREAD`)
- `LC_LOAD_DYLIB` → shared library dependencies
- `LC_CODE_SIGNATURE` → code signing blob
- `__DATA_CONST.__got` → Global Offset Table
- `__DATA.__la_symbol_ptr` → Lazy symbol pointers (like PLT)

```python
# File identification
file binary                    # "Mach-O 64-bit executable arm64" or "x86_64"
otool -l binary               # Load commands (segments, dylibs, entry point)
otool -L binary               # Linked dynamic libraries

# Universal (fat) binaries — multiple architectures in one file
lipo -info universal_binary    # List architectures
lipo universal_binary -thin arm64 -output binary_arm64  # Extract one arch

# Segments and sections
otool -l binary | grep -A5 "segment\|section"
# Key segments: __TEXT (code), __DATA (globals), __LINKEDIT (symbols)
# Key sections: __text (instructions), __cstring (C strings), __objc_methname
```

**Expected:** Produce the intermediate result or answer.

### exploitation: Code Signing & Entitlements

**CTF relevance:** Patched binaries need re-signing to run on macOS. Ad-hoc signing (`-s -`) works for local testing.

```python
# Check code signature
codesign -dvvv binary
codesign --verify binary

# Extract entitlements (capability permissions)
codesign -d --entitlements - binary
# Key entitlements: com.apple.security.app-sandbox, com.apple.security.network.client

# Remove code signature (for patching)
codesign --remove-signature binary

# Re-sign (ad-hoc, for testing)
codesign -f -s - binary
```

**Expected:** Produce the intermediate result or answer.

### exploitation: Objective-C Runtime RE

**Objective-C in disassembly:**

**class-dump alternatives:**
- `dsdump` — faster, supports Swift + Objective-C
- `otool -oV binary` — dump Objective-C segments
- Ghidra: Enable "Objective-C" analyzer in Analysis Options

```python
# Dump Objective-C class info
class-dump binary > classes.h
# Shows: @interface, @protocol, method signatures with types

# Runtime inspection with lldb
(lldb) expression -l objc -O -- [NSClassFromString(@"ClassName") new]
(lldb) expression -l objc -O -- [[ClassName alloc] init]

# Method swizzling detection (anti-tamper)
# Look for: method_exchangeImplementations, class_replaceMethod

# objc_msgSend(receiver, selector, ...) is THE dispatch mechanism
# RDI = self (receiver), RSI = selector (char* method name)

# In Ghidra/IDA, look for:
objc_msgSend(obj, "checkPassword:", input)
# Selector strings are in __objc_methname section
# Cross-reference selectors to find implementations
```

**Expected:** Produce the intermediate result or answer.

### exploitation: Swift Binary Reversing

**Swift in disassembly:**

**Ghidra for Swift:** Enable "Swift" language module. Swift metadata sections (`__swift5_types`, `__swift5_proto`) contain type descriptors that Ghidra can parse.

```python
# Detect Swift
strings binary | grep "swift"
otool -l binary | grep "swift"   # __swift5_* sections

# Swift demangling
swift demangle 's14MyApp0A8ClassC10checkInput6resultSbSS_tF'
# → MyApp.MyAppClass.checkInput(result: String) -> Bool

# xcrun swift-demangle : pointer to ContiguousArrayStorage (header + elements)
# Dictionary: hash table with open addressing
```

**Expected:** Produce the intermediate result or answer.

### exploitation: iOS App Analysis

**Jailbreak detection and bypass:**

```python
# Extract IPA (iOS app package)
unzip app.ipa -d extracted/
ls extracted/Payload/*.app/

# Check if encrypted (App Store encryption / FairPlay DRM)
otool -l extracted/Payload/*.app/binary | grep -A4 "LC_ENCRYPTION_INFO"
# cryptid = 1 means encrypted, 0 means decrypted

# Decrypt with frida-ios-dump (requires jailbroken device)
# Or use Clutch / bfdecrypt on device
frida-ios-dump -H jailbroken_ip -p 22 "App Name"

# Analyze decrypted binary
class-dump decrypted_binary > headers.h

// Common jailbreak checks:
// 1. Check for Cydia/Sileo
// 2. Check /private/var/lib/apt
// 3. fork() succeeds (sandboxed apps can't fork)
// 4. Open /etc/apt, /bin/sh with write
// 5. Check for substrate/substitute libraries

// Frida bypass:
var paths = ["/Applications/Cydia.app", "/bin/sh", "/etc/apt",
             "/private/var/lib/apt", "/usr/bin/ssh"];
Interceptor.attach(Module.findExportByName(null, "access"), {
    onEnter(args) {
        this.path = Memory.readUtf8String(args[0]);
    },
    onLeave(retval) {
        if (paths.some(p => this.path && this.path.includes(p))) {
            retval.replace(-1);  // File not found
        }
    }
});
```

**Expected:** Produce the intermediate result or answer.

### exploitation: dyld / Dynamic Linking

---

```python
# DYLD environment variables (for analysis, blocked in hardened runtime)
DYLD_PRINT_LIBRARIES=1 ./binary       # Print loaded dylibs
DYLD_INSERT_LIBRARIES=hook.dylib ./binary  # Inject dylib (like LD_PRELOAD)
# Note: SIP (System Integrity Protection) blocks this for system binaries

# Inspect dyld shared cache (contains all system frameworks)
dyld_shared_cache_util -list /System/Cryptexes/OS/System/Library/dyld/dyld_shared_cache_arm64e
```

**Expected:** Produce the intermediate result or answer.

### exploitation: Firmware Extraction

**Hardware extraction methods (physical access):**

```python
# binwalk — firmware analysis and extraction
binwalk firmware.bin                        # Identify embedded filesystems, compressed data
binwalk -e firmware.bin                     # Extract all identified components
binwalk -Me firmware.bin                    # Recursive extraction (matryoshka)
binwalk --dd='.*' firmware.bin              # Extract everything raw

# Manual extraction by signature
strings firmware.bin | head -50             # Look for version strings, filesystem markers
hexdump -C firmware.bin | grep "hsqs"       # SquashFS magic
hexdump -C firmware.bin | grep "UBI#"       # UBI magic

UART:  Serial console — often gives root shell or bootloader access
       Tools: USB-UART adapter, baudrate detection (usually 115200)
       Identify: 4 pins (GND, TX, RX, VCC), use multimeter

JTAG:  Direct CPU debug — read/write flash, halt CPU, set breakpoints
       Tools: OpenOCD, J-Link, Bus Pirate
       Identify: 10/14/20-pin header, use JTAGulator for auto-detection

SPI Flash: Direct chip read — dump entire firmware
           Tools: flashrom, CH341A programmer
           Identify: 8-pin SOIC chip (Winbond, Macronix, etc.)

eMMC:  Embedded MMC — common in routers, phones
       Tools: eMMC reader, direct solder to test pads
```

**Expected:** Produce the intermediate result or answer.

### exploitation: Firmware Unpacking

Use the supplied code for Firmware Unpacking.

```python
# SquashFS (most common in routers)
unsquashfs -d output/ squashfs-root.sqfs
# If custom compression: try different compressors (-comp xz|lzma|lzo|gzip)

# JFFS2
jefferson -d output/ jffs2.img

# UBI/UBIFS
ubireader_extract_images firmware.ubi
ubireader_extract_files ubifs.img

# CPIO (initramfs)
cpio -idv < initramfs.cpio

# Device tree blob
dtc -I dtb -O dts -o output.dts device_tree.dtb

# Kernel extraction
binwalk -e firmware.bin
# Look for: zImage, uImage, vmlinux
# Extract vmlinux from compressed: vmlinux-to-elf tool
```

**Expected:** Produce the intermediate result or answer.

### exploitation: Architecture-Specific Notes

**ARM (most common in IoT):**

**ARM64/AArch64:** See platforms-hardware.md for AArch64 calling convention, ROP gadgets, and qemu-aarch64-static emulation.

**MIPS (routers, embedded):**

**RISC-V:** See main tools.md for Capstone disassembly and platforms-hardware.md for advanced extensions and debugging.

```python
# Cross-toolchain
apt install gcc-arm-linux-gnueabihf gdb-multiarch

# QEMU emulation
qemu-arm -L /usr/arm-linux-gnueabihf/ ./arm_binary
qemu-arm -g 1234 ./arm_binary    # Start GDB server on port 1234
gdb-multiarch -ex 'target remote :1234' ./arm_binary

# ARM vs Thumb: ARM instructions are 4 bytes, Thumb are 2 bytes
# LSB of function pointer indicates mode: 0=ARM, 1=Thumb
# Ghidra: Right-click → Processor Options → ARM/Thumb mode

# Big-endian vs little-endian — check ELF header or file command
file binary    # "MIPS, MIPS32 rel2 (MIPS-II), big-endian" or "little-endian"

# Emulation
qemu-mips -L /usr/mips-linux-gnu/ ./mips_binary         # Big-endian
qemu-mipsel -L /usr/mipsel-linux-gnu/ ./mipsel_binary   # Little-endian

# Key MIPS patterns:
# Branch delay slots — instruction AFTER branch always executes
# $gp (global pointer) — used for PIC, points to .got
# lui + addiu pair — loads 32-bit constant (upper 16 + lower 16)
```

**Expected:** Produce the intermediate result or answer.

### analysis: Recognize Automotive / CAN Bus RE

s: Seed-key bypass: Reverse the key derivation algorithm from ECU firmware CAN message replay: Capture legitimate command, replay to unlock feature Firmware extraction from ECU via UDS/KWP2000

### exploitation: Automotive / CAN Bus RE

Apply the documented automotive / can bus re technique with challenge-specific parameters and inspect the result.

```bash
# CAN bus interface setup
sudo ip link set can0 type can bitrate 500000
sudo ip link set up can0

# Capture CAN traffic
candump can0                               # Live capture
candump -l can0                            # Log to file
cansniffer can0                            # Filter/highlight changes

# Replay CAN messages
canplayer -I logfile.log can0
cansend can0 7DF#0201000000000000          # Send single frame (OBD-II request)

# UDS (Unified Diagnostic Services) — common in automotive CTF
# Service 0x27: Security Access (seed-key authentication)
# Service 0x2E: Write Data By Identifier
# Service 0x31: Routine Control

# Decode CAN frames
# ID: 11-bit or 29-bit identifier
# DLC: Data Length Code (0-8 bytes)
# Data: up to 8 bytes payload
```

### analysis: Recognize RISC-V QEMU Execution with GLIBC Symbol Version Patching (Pwn2Win 2018)

Challenge binary targets a RISC-V Debian that isn't available natively. Extract the Debian libc6 and dynamic linker, then patch the binary's required GLIBC symbol version (e.g., GLIBC_2.25 → GLIBC_2.27) in a hex editor so the available libc can serve it. Run with qemu-riscv64 -L .

### exploitation: RISC-V QEMU Execution with GLIBC Symbol Version Patching (Pwn2Win 2018)

Apply the documented risc-v qemu execution with glibc symbol version patching (pwn2win 2018) technique with challenge-specific parameters and inspect the result.

```bash
ar x libc6_2.27-5_riscv64.deb && tar xf data.tar.xz
sed 's@GLIBC_2.25@GLIBC_2.27@g' -i binary
# Patch the symbol version hash too
objdump -p binary   # note old hash
# replace bytes with xxd / hexedit
qemu-riscv64 -L ./sysroot ./binary
```

### analysis: Recognize APK Certificate SHA-256 as AES Key (ASIS Finals 2018)

Android app derives its AES key from SHA-256(packageInfo.signatures[0].toByteArray()), truncated to 16 bytes. Because the signing cert is embedded in the APK, the key is recoverable offline — no reverse engineering of native code required.

### exploitation: APK Certificate SHA-256 as AES Key (ASIS Finals 2018)

Apply the documented apk certificate sha-256 as aes key (asis finals 2018) technique with challenge-specific parameters and inspect the result.

```python
from hashlib import sha256
import base64, zipfile

cert = zipfile.ZipFile('app.apk').read('META-INF/CERT.RSA')
key  = base64.b64encode(sha256(cert).digest())[:16]
# Decrypt config resources with AES-ECB using this key
```

### analysis: Recognize Moxie ISA Custom Opcode Discovery (SECCON 2018)

Binary is compiled for Moxie (obscure CPU architecture). strings on the ELF reveals a help banner declaring custom opcodes SETRSEED (0x16) and GETRAND (0x17), with a non-standard xorshift32 implementation. Emulate those opcodes in Python to recover the PRNG stream, then XOR the ciphertext with the sequence.

### exploitation: Moxie ISA Custom Opcode Discovery (SECCON 2018)

Apply the documented moxie isa custom opcode discovery (seccon 2018) technique with challenge-specific parameters and inspect the result.

```python
def xorshift32(s):
    s ^= (s > 17)
    s ^= (s << 15) & 0xffffffff     # Note: *not* standard (<< 5)
    return s & 0xffffffff
```

### analysis: Recognize Unity APK Assembly-CSharp.dll Runtime Patch (SECCON 2018)

Unity game ships compiled C# game logic in assets/bin/Data/Managed/Assembly-CSharp.dll. Decompile with dnSpy/ILSpy, modify the Update() or Start() methods (e.g., remove rotation animations that hide the flag), recompile, repack the APK with apktool, resign with jarsigner, install on emulator.

### exploitation: Unity APK Assembly-CSharp.dll Runtime Patch (SECCON 2018)

Apply the documented unity apk assembly-csharp.dll runtime patch (seccon 2018) technique with challenge-specific parameters and inspect the result.

```bash
apktool d game.apk -o game_src
# Replace game_src/assets/bin/Data/Managed/Assembly-CSharp.dll with patched version
apktool b game_src -o patched.apk
jarsigner -keystore debug.keystore -storepass android patched.apk androiddebugkey
adb install -r patched.apk
```

### analysis: Recognize Il2CppDumper for Unity IL2CPP Metadata Recovery (SECCON 2018)

Modern Unity games compile to IL2CPP (native code plus metadata) instead of shipping Assembly-CSharp.dll. Use Il2CppDumper against libil2cpp.so plus assets/bin/Data/Managed/Metadata/global-metadata.dat to recover pseudo-C#, then grep the output for endpoint strings, API paths, or crypto constants.

### exploitation: Il2CppDumper for Unity IL2CPP Metadata Recovery (SECCON 2018)

Apply the documented il2cppdumper for unity il2cpp metadata recovery (seccon 2018) technique with challenge-specific parameters and inspect the result.

```bash
Il2CppDumper libil2cpp.so global-metadata.dat out/
grep -r "https://" out/  # find hardcoded endpoints
```

## Lessons Learned

- Identify the challenge class before choosing a tool.
- Document the exact command/script that produced the answer.

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/platforms.md`
- Commit: ``
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/platforms.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms.md#automotive-can-bus-re
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms.md#risc-v-qemu-execution-with-glibc-symbol-version-patching-pwn2win-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms.md#apk-certificate-sha-256-as-aes-key-asis-finals-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms.md#moxie-isa-custom-opcode-discovery-seccon-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms.md#unity-apk-assembly-csharpdll-runtime-patch-seccon-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms.md#il2cppdumper-for-unity-il2cpp-metadata-recovery-seccon-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
