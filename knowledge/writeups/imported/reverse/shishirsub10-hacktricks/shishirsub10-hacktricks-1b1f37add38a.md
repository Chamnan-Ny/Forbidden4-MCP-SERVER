# macOS Dyld Process

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B343366F7ABF7B0`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-library-injection/macos-dyld-process.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-library-injection/macos-dyld-process.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The real entrypoint of a Mach-o binary is the dynamic linked, defined in LC_LOAD_DYLINKER usually is /usr/lib/dyld. This linker will need to locate all the executables libraries, map them in memory and link all the non-lazy libraries. Only after this process, the entry-point of the binary will be executed. Of course, dyld doesn't have any dependencies (it uses syscalls and libSystem excerpts). {% hint style="danger" %} If this linker contains any vulnerability, as it's being executed before executing any binary (even highly privileged ones), it would be possible to escalate privileges. {% endhint %}

## Concept

The real entrypoint of a Mach-o binary is the dynamic linked, defined in LC_LOAD_DYLINKER usually is /usr/lib/dyld. This linker will need to locate all the executables libraries, map them in memory and link all the non-lazy libraries. Only after this process, the entry-point of the binary will be executed. Of course, dyld doesn't have any dependencies (it uses syscalls and libSystem excerpts). {% hint style="danger" %} If this linker contains any vulnerability, as it's being executed before executing any binary (even highly privileged ones), it would be possible to escalate privileges. {% endhint %}

## Objective

Reproduce the documented solution for macOS Dyld Process and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Finding lazy symbols
- Finding lazy symbols (command 2)
- Finding lazy symbols (command 3)
- apple\[] argument vector

## Tools

objdump, strings, file

## Phases

### analysis: Finding lazy symbols

Interesting disassembly part: It's possible to see that the jump to call printf is going to TEXT.stubs: In the disassemble of the stubs section: you can see that we are jumping to the address of the GOT, which in this case is resolved non-lazy and will contain the address of the printf function. In other situations instead of directly jumping to the GOT, it could jump to DATA.la_symbol_ptr which will load a value that represents the function that it's trying to load, then jump to TEXT.stub_helpe

```c
//gcc load.c -o load
#include 
int main (int argc, char **argv, char **envp, char **apple)
{
    printf("Hi\n");
}
```

### analysis: Finding lazy symbols (command 2)

Interesting disassembly part: It's possible to see that the jump to call printf is going to TEXT.stubs: In the disassemble of the stubs section: you can see that we are jumping to the address of the GOT, which in this case is resolved non-lazy and will contain the address of the printf function. In other situations instead of directly jumping to the GOT, it could jump to DATA.la_symbol_ptr which will load a value that represents the function that it's trying to load, then jump to TEXT.stub_helpe

Documented artifact:
; objdump -d ./load
100003f7c: 90000000    	adrp	x0, 0x100003000 
100003f80: 913e9000    	add	x0, x0, #4004
100003f84: 94000005    	bl	0x100003f98

### analysis: Finding lazy symbols (command 3)

Interesting disassembly part: It's possible to see that the jump to call printf is going to TEXT.stubs: In the disassemble of the stubs section: you can see that we are jumping to the address of the GOT, which in this case is resolved non-lazy and will contain the address of the printf function. In other situations instead of directly jumping to the GOT, it could jump to DATA.la_symbol_ptr which will load a value that represents the function that it's trying to load, then jump to TEXT.stub_helpe

```bash
objdump --section-headers ./load

./load:	file format mach-o arm64

Sections:
Idx Name          Size     VMA              Type
  0 __text        00000038 0000000100003f60 TEXT
  1 __stubs       0000000c 0000000100003f98 TEXT
  2 __cstring     00000004 0000000100003fa4 DATA
  3 __unwind_info 00000058 0000000100003fa8 DATA
  4 __got         00000008 0000000100004000 DATA
```

### analysis: apple\[] argument vector

In macOS the main function receives actually 4 arguments instead of 3. The fourth is called apple and each entry is in the form key=value. For example: Result: {% hint style="success" %} By the time these values reaches the main function, sensitive information has already been removed from them or it would have been a data leak. {% endhint %} it's possible to see all these interesting values debugging before getting into main with: lldb ./apple (lldb) target create "./a" Current executable set t

```c
// gcc apple.c -o apple
#include 
int main (int argc, char **argv, char **envp, char **apple)
{
    for (int i=0; apple[i]; i++)
        printf("%d: %s\n", i, apple[i])
}
```

### analysis: apple\[] argument vector (command 2)

In macOS the main function receives actually 4 arguments instead of 3. The fourth is called apple and each entry is in the form key=value. For example: Result: {% hint style="success" %} By the time these values reaches the main function, sensitive information has already been removed from them or it would have been a data leak. {% endhint %} it's possible to see all these interesting values debugging before getting into main with: lldb ./apple (lldb) target create "./a" Current executable set t

Documented artifact:
0: executable_path=./a
1:
2:
3:
4: ptr_munge=
5: main_stack=
6: executable_file=0x1a01000012,0x5105b6a
7: dyld_file=0x1a01000012,0xfffffff0009834a
8: executable_cdhash=757a1b08ab1a79c50a66610f3adbca86dfd3199b
9: executable_boothash=f32448504e788a2c5935e372d22b7b18372aa5aa
10: arm64e_abi=os
11: th_port=

### analysis: debug dyld

Interesting env variables that helps to understand what is dyld doing: DYLD\_PRINT\_LIBRARIES Check each library that is loaded: DYLD\_PRINT\_SEGMENTS Check how is each library loaded: DYLD\_PRINT\_INITIALIZERS Print when each library initializer is running:

**Expected:** DYLD_PRINT_LIBRARIES=1 ./apple
dyld[19948]:  /private/tmp/a
dyld[19948]:  /usr/lib/libSystem.B.dylib
dyld[19948]:  /usr/lib/system/libcache.dylib
dyld[19948]:  /usr/lib/system/libcommonCrypto.dylib
dyld[19948]:  /usr/lib/system/libcompiler_rt.dylib
dyld[19948]:  /usr/lib/system/libcopyfile.dylib
dyld[19948]:  /usr/lib/system/libcorecrypto.dylib
dyld[19948]:  /usr/lib/system/libdispatch.dylib
dyld[19948]:  /usr/lib/system/libdyld.dylib
dyld[19948]:  /usr/lib/system/libkeymgr.dylib
dyld[19948]:  /usr/lib/system/libmacho.dylib
[...]
...
DYLD_PRINT_SEGMENTS=1 ./apple
dyld[21147]: re-using existing shared cache (/System/Volumes/Preboot/Cryptexes/OS/System/Library/dyld/dyld_shared_cache_arm64e):
dyld[21147]:         0x181944000->0x1D5D4BFFF init=5, max=5 __TEXT
dyld[21147]:

### analysis: Others

DYLD_BIND_AT_LAUNCH: Lazy bindings are resolved with non lazy ones DYLD_DISABLE_PREFETCH: DIsable pre-fetching of \_\_DATA and \_\_LINKEDIT content DYLD_FORCE_FLAT_NAMESPACE: Single-level bindings DYLD_[FRAMEWORK/LIBRARY]_PATH | DYLD_FALLBACK_[FRAMEWORK/LIBRARY]_PATH | DYLD_VERSIONED_[FRAMEWORK/LIBRARY]_PATH: Resolution paths DYLD_INSERT_LIBRARIES: Load an specifc library DYLD_PRINT_TO_FILE: Write dyld debug in a file DYLD_PRINT_APIS: Print libdyld API calls DYLD_PRINT_APIS_APP: Print libdyld AP

```bash
strings /usr/lib/dyld | grep "^DYLD_" | sort -u
```

### analysis: Others (command 2)

DYLD_BIND_AT_LAUNCH: Lazy bindings are resolved with non lazy ones DYLD_DISABLE_PREFETCH: DIsable pre-fetching of \_\_DATA and \_\_LINKEDIT content DYLD_FORCE_FLAT_NAMESPACE: Single-level bindings DYLD_[FRAMEWORK/LIBRARY]_PATH | DYLD_FALLBACK_[FRAMEWORK/LIBRARY]_PATH | DYLD_VERSIONED_[FRAMEWORK/LIBRARY]_PATH: Resolution paths DYLD_INSERT_LIBRARIES: Load an specifc library DYLD_PRINT_TO_FILE: Write dyld debug in a file DYLD_PRINT_APIS: Print libdyld API calls DYLD_PRINT_APIS_APP: Print libdyld AP

```bash
find . -type f | xargs grep strcmp| grep key,\ \" | cut -d'"' -f2 | sort -u
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-library-injection/macos-dyld-process.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-library-injection/macos-dyld-process.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
