# macOS Apps - Inspecting, debugging and Fuzzing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2EF5D38E853DCEC0`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-apps-inspecting-debugging-and-fuzzing/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-apps-inspecting-debugging-and-fuzzing/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Taskexplorer is useful to see the libraries used by a binary, the files it's using and the network connections.\ It also checks the binary processes against virustotal and show information about the binary.

## Concept

Taskexplorer is useful to see the libraries used by a binary, the files it's using and the network connections.\ It also checks the binary processes against virustotal and show information about the binary.

## Objective

Reproduce the documented solution for macOS Apps - Inspecting, debugging and Fuzzing and recover the flag.

## Prerequisites

- Install: brew install --cask jtool2

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- otool & objdump & nm
- otool & objdump & nm (command 2)
- otool & objdump & nm (command 3)
- jtool2 & Disarm

## Tools

curl, python, objdump, strings, file, ghidra

## Phases

### exfiltration: otool & objdump & nm

{% code overflow="wrap" %}

```bash
otool -L /bin/ls #List dynamically linked libraries
otool -tv /bin/ps #Decompile application
```

### exfiltration: otool & objdump & nm (command 2)

{% code overflow="wrap" %}

```bash
objdump -m --dylibs-used /bin/ls #List dynamically linked libraries
objdump -m -h /bin/ls # Get headers information
objdump -m --syms /bin/ls # Check if the symbol table exists to get function names
objdump -m --full-contents /bin/ls # Dump every section
objdump -d /bin/ls # Dissasemble the binary
objdump --disassemble-symbols=_hello --x86-asm-syntax=intel toolsdemo #Disassemble a function using intel flavour
```

### exfiltration: otool & objdump & nm (command 3)

{% code overflow="wrap" %}

```bash
nm -m ./tccd # List of symbols
```

### analysis: jtool2 & Disarm

You can download disarm from here. You can download jtool2 here or install it with brew. {% hint style="danger" %} jtool is deprecated in favour of disarm {% endhint %}

```bash
ARCH=arm64e disarm -c -i -I --signature /path/bin # Get bin info and signature
ARCH=arm64e disarm -c -l /path/bin # Get binary sections
ARCH=arm64e disarm -c -L /path/bin # Get binary commands (dependencies included)
ARCH=arm64e disarm -c -S /path/bin # Get symbols (func names, strings...)
ARCH=arm64e disarm -c -d /path/bin # Get disasembled
jtool2 -d __DATA.__const myipc_server | grep MIG # Get MIG info
```

### analysis: jtool2 & Disarm (command 2)

You can download disarm from here. You can download jtool2 here or install it with brew. {% hint style="danger" %} jtool is deprecated in favour of disarm {% endhint %}

```bash
# Install
brew install --cask jtool2

jtool2 -l /bin/ls # Get commands (headers)
jtool2 -L /bin/ls # Get libraries
jtool2 -S /bin/ls # Get symbol info
jtool2 -d /bin/ls # Dump binary
jtool2 -D /bin/ls # Decompile binary

# Get signature information
ARCH=x86_64 jtool2 --sig /System/Applications/Automator.app/Contents/MacOS/Automator

# Get MIG information
jtool2 -d __DATA.__const myipc_server | grep MIG
```

### analysis: Codesign / ldid

{% hint style="success" %} Codesign can be found in macOS while ldid can be found in iOS {% endhint %}

```bash
# Get signer
codesign -vv -d /bin/ls 2>&1 | grep -E "Authority|TeamIdentifier"

# Check if the app’s contents have been modified
codesign --verify --verbose /Applications/Safari.app

# Get entitlements from the binary
codesign -d --entitlements :- /System/Applications/Automator.app # Check the TCC perms

# Check if the signature is valid
spctl --assess --verbose /Applications/Safari.app

# Sign a binary
codesign -s  toolsdemo

# Get signature info
ldid -h 

# Get entitlements
ldid -e 

# Change entilements
## /tmp/entl.xml is a XML file with the new entitlements to add
ldid -S/tmp/entl.xml
```

### analysis: hdiutil

This tool allows to mount Apple disk images (.dmg) files to inspect them before running anything: It will be mounted in /Volumes

```bash
hdiutil attach ~/Downloads/Firefox\ 58.0.2.dmg
```

### exfiltration: Dynadump

Dynadump is a tool to class-dump Objective-C binaries. The github specifies dylibs but this also works with executables. At the time of the writing, this is currently the one that works the best.

```bash
./dynadump dump /path/to/bin
```

### exfiltration: ICDump

iCDump is a modern and cross-platform Objective-C class dump. Compared to existing tools, iCDump can run independently from the Apple ecosystem and it exposes Python bindings.

```python
import icdump
metadata = icdump.objc.parse("/path/to/bin")

print(metadata.to_decl())
```

### analysis: Static Swift analysis

With Swift binaries, since there is Objective-C compatibility, sometimes you can extract declarations using class-dump but not always. With the jtool -l or otool -l command lines it's possible ti find several sections that start with swift5 prefix: You can find further information about the information stored in these section in this blog post. Moreover, Swift binaries might have symbols (for example libraries need to store symbols so its functions can be called). The symbols usually have the in

```bash
# Ghidra plugin
https://github.com/ghidraninja/ghidra_scripts/blob/master/swift_demangler.py

# Swift cli
swift demangle
```

**Expected:** jtool2 -l /Applications/Stocks.app/Contents/MacOS/Stocks
LC 00: LC_SEGMENT_64              Mem: 0x000000000-0x100000000    __PAGEZERO
LC 01: LC_SEGMENT_64              Mem: 0x100000000-0x100028000    __TEXT
    [...]
    Mem: 0x100026630-0x100026d54        __TEXT.__swift5_typeref
    Mem: 0x100026d60-0x100027061        __TEXT.__swift5_reflstr
    Mem: 0x100027064-0x1000274cc        __TEXT.__swift5_fieldmd
    Mem: 0x1000274cc-0x100027608        __TEXT.__swift5_capture
    [...]

### analysis: dtrace

It allows users access to applications at an extremely low level and provides a way for users to trace programs and even change their execution flow. Dtrace uses probes which are placed throughout the kernel and are at locations such as the beginning and end of system calls. DTrace uses the dtrace_probe_create function to create a probe for each system call. These probes can be fired in the entry and exit point of each system call. The interaction with DTrace occur through /dev/dtrace which is o

```bash
dtrace -l | head
   ID   PROVIDER            MODULE                          FUNCTION NAME
    1     dtrace                                                     BEGIN
    2     dtrace                                                     END
    3     dtrace                                                     ERROR
   43    profile                                                     profile-97
   44    profile                                                     profile-199
```

### analysis: Examples

Run man -k dtrace to list the DTrace scripts available. Example: sudo dtruss -n binary In line script

```bash
#Count the number of syscalls of each running process
sudo dtrace -n 'syscall:::entry {@[execname] = count()}'
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-apps-inspecting-debugging-and-fuzzing/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-apps-inspecting-debugging-and-fuzzing/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
