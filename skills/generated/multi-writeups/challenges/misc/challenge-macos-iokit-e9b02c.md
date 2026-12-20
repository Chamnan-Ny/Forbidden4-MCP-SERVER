---
id: challenge-macos-iokit-e9b02c
name: macOS IOKit
description: The I/O Kit is an open-source, object-oriented device-driver framework in the XNU kernel, handles dynamically loaded device drivers. It allows modular code to be added to the kernel on-the-fly, supporting diverse hardware. IOKit drivers will basically export functions from the kernel. These function parameter types are predefined and are verified. Moreover, similar to XPC, IOKit is just another layer on top of Mach messages. IOKit XNU kernel code is opensourced by Apple in https://github.com/apple-oss-distributions/xnu/tree/main/iokit. Moreover, the user space IOKit components are also opensou
category: misc
triggers: [macos iokit, ai_prompt_injection, unknown, macos, iokit]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-9bf9d6f68e39
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# macOS IOKit

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-9bf9d6f68e39.json` (`TECH-505B999CADB2EB70`)
**Source validation:** `imported`

## When to use

- macOS IOKit
- ai_prompt_injection
- Unknown

## Steps

### 1. Basic Information

The I/O Kit is an open-source, object-oriented device-driver framework in the XNU kernel, handles dynamically loaded device drivers. It allows modular code to be added to the kernel on-the-fly, supporting diverse hardware. IOKit drivers will basically export functions from the kernel. These function parameter types are predefined and are verified. Moreover, similar to XPC, IOKit is just another layer on top of Mach messages. IOKit XNU kernel code is opensourced by Apple in https://github.com/app

```bash
# Get demangled symbols
nm -C com.apple.driver.AppleJPEGDriver

# Demangled symbols from stdin
c++filt
__ZN16IOUserClient202222dispatchExternalMethodEjP31IOExternalMethodArgumentsOpaquePK28IOExternalMethodDispatch2022mP8OSObjectPv
IOUserClient2022::dispatchExternalMethod(unsigned int, IOExternalMethodArgumentsOpaque*, IOExternalMethodDispatch2022 const*, unsigned long, OSObject*, void*)
```

### 2. Drivers

In macOS they are located in: /System/Library/Extensions KEXT files built into the OS X operating system. /Library/Extensions KEXT files installed by 3rd party software In iOS they are located in: /System/Library/Extensions Until the number 9 the listed drivers are loaded in the address 0. This means that those aren't real drivers but part of the kernel and they cannot be unloaded. In order to find specific extensions you can use: To load and unload kernel extensions do:

```bash
#Use kextstat to print the loaded drivers
kextstat
Executing: /usr/bin/kmutil showloaded
No variant specified, falling back to release
Index Refs Address            Size       Wired      Name (Version) UUID 
    1  142 0                  0          0          com.apple.kpi.bsd (20.5.0) 52A1E876-863E-38E3-AC80-09BBAB13B752 <>
    2   11 0                  0          0          com.apple.kpi.dsep (20.5.0) 52A1E876-863E-38E3-AC80-09BBAB13B752 <>
    3  170 0                  0          0          com.apple.kpi.iokit (20.5.0) 52A1E876-863E-38E3-AC80-09BBAB13B752 <>
    4    0 0                  0          0          com.apple.kpi.kasan (20.5.0) 52A1E876-863E-38E3-AC80-09BBAB13B752 <>
    5  175 0                  0          0          com.apple.kpi.libkern (20.5.0) 52A1E876-863E-38E3-AC80-09BBAB13B752 <>
    6  154 0                  0          0          com.apple.kpi.mach (20.5.0) 52A1E876-863E-38E3-AC80-09BBAB13B752 <>
    7   88 0                  0          0          com.apple.kpi.private (20.5.0) 52A1E876-863E-38E3-AC80-09BBAB13B752 <>
    8  106 0                  0          0          com.apple.kpi.unsupported (20.5.0) 52A1E876-863E-38E3-AC80-09BBAB13B752 <>
    9    2 0xffffff8003317000 0xe000     0xe000     com.apple.kec.Libm (1) 6C1342CC-1D74-3D0F-BC43-97D5AD38200A 
   10   12 0xffffff8003544000 0x92000    0x92000    com.apple.kec.corecrypto (11.1) F5F1255F-6552-3CF4-A9DB-D60EFDEB4A9A
```

### 3. Drivers (command 2)

In macOS they are located in: /System/Library/Extensions KEXT files built into the OS X operating system. /Library/Extensions KEXT files installed by 3rd party software In iOS they are located in: /System/Library/Extensions Until the number 9 the listed drivers are loaded in the address 0. This means that those aren't real drivers but part of the kernel and they cannot be unloaded. In order to find specific extensions you can use: To load and unload kernel extensions do:

```bash
kextfind -bundle-id com.apple.iokit.IOReportFamily #Search by full bundle-id
kextfind -bundle-id -substring IOR #Search by substring in bundle-id
```

### 4. Drivers (command 3)

In macOS they are located in: /System/Library/Extensions KEXT files built into the OS X operating system. /Library/Extensions KEXT files installed by 3rd party software In iOS they are located in: /System/Library/Extensions Until the number 9 the listed drivers are loaded in the address 0. This means that those aren't real drivers but part of the kernel and they cannot be unloaded. In order to find specific extensions you can use: To load and unload kernel extensions do:

```bash
kextload com.apple.iokit.IOReportFamily
kextunload com.apple.iokit.IOReportFamily
```

### 5. IORegistry

The IORegistry is a crucial part of the IOKit framework in macOS and iOS which serves as a database for representing the system's hardware configuration and state. It's a hierarchical collection of objects that represent all the hardware and drivers loaded on the system, and their relationships to each other. You can get the IORegistry using the cli ioreg to inspect it from the console (specially useful for iOS). You could download IORegistryExplorer from Xcode Additional Tools from https://deve

```bash
ioreg -l #List all
ioreg -w 0 #Not cut lines
ioreg -p  #Check other plane
```

**Expected:** shows the provider-client relationships between these objects.

### 6. Driver Comm Code Example

The following code connects to the IOKit service "YourServiceNameHere" and calls the function inside the selector 0. For it: it first calls IOServiceMatching and IOServiceGetMatchingServices to get the service. It then establish a connection calling IOServiceOpen. And it finally calls a function with IOConnectCallScalarMethod indicating the selector 0 (the selector is the number the function you want to call has assigned). There are other functions that can be used to call IOKit functions apart Documented artifact: #import #import int main(int argc, const char * argv[]) { @autoreleasepool { // Get a reference to the service using its name CFMutableDictionaryRef matchingDict = IOServiceMatching("YourServiceNameHere"); if (matchingDict == NULL) { NSLog(@"Failed to create matching dictionary"); return -1; } // Obtain an iterator over all matching services io_iterator_t iter; kern_return_t kr = IOServiceGetMatchingServices(kIOMasterPortDefault, matchingDict, &iter); if (kr != KERN_SUCCESS)

### 7. Reversing driver entrypoint

You could obtain these for example from a firmware image (ipsw). Then, load it into your favourite decompiler. You could start decompiling the externalMethod function as this is the driver function that will be receiving the call and calling the correct function: That awful call demagled means: {% code overflow="wrap" %} Note how in the previous definition the self param is missed, the good definition would be: {% code overflow="wrap" %} Actually, you can find the real definition in https://gith

```bash
IOUserClient2022::dispatchExternalMethod(unsigned int, IOExternalMethodArgumentsOpaque*, IOExternalMethodDispatch2022 const*, unsigned long, OSObject*, void*)
```

### 8. Reversing driver entrypoint (command 2)

You could obtain these for example from a firmware image (ipsw). Then, load it into your favourite decompiler. You could start decompiling the externalMethod function as this is the driver function that will be receiving the call and calling the correct function: That awful call demagled means: {% code overflow="wrap" %} Note how in the previous definition the self param is missed, the good definition would be: {% code overflow="wrap" %} Actually, you can find the real definition in https://gith

```bash
IOUserClient2022::dispatchExternalMethod(self, unsigned int, IOExternalMethodArgumentsOpaque*, IOExternalMethodDispatch2022 const*, unsigned long, OSObject*, void*)
```

### 9. Reversing driver entrypoint (command 3)

You could obtain these for example from a firmware image (ipsw). Then, load it into your favourite decompiler. You could start decompiling the externalMethod function as this is the driver function that will be receiving the call and calling the correct function: That awful call demagled means: {% code overflow="wrap" %} Note how in the previous definition the self param is missed, the good definition would be: {% code overflow="wrap" %} Actually, you can find the real definition in https://gith

```bash
IOUserClient2022::dispatchExternalMethod(uint32_t selector, IOExternalMethodArgumentsOpaque *arguments,
    const IOExternalMethodDispatch2022 dispatchArray[], size_t dispatchArrayCount,
    OSObject * target, void * reference)
```

## Placeholders to review

`UUID`, `AC80`, `BC43`, `F5F1255F`, `A9DB`, `D60EFDEB4A9A`, `IOR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
