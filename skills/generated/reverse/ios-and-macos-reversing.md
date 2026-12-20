---
id: ios-and-macos-reversing
name: iOS and macOS reversing
description: Mach-O, dyld shared cache, kernelcache, code signing, PAC, and Objective-C/Swift metadata.
category: reverse
triggers: [ios, macos, mach-o, pac, reversing]
tools: [IDA]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-ios-and-macos-reversing
source_type: technique
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [Ghidra, jtool2, ida_kernelcache]
---
# iOS and macOS reversing

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-ios-and-macos-reversing.json` (`TECH-0626EB0E271482DD`)
**Source validation:** `imported`

## When to use

- iOS
- macOS
- Mach-O
- PAC

## Steps

### 1. Identify the binary/cache

Check Mach-O slices, load commands, entitlements, and whether it is a kext/kernelcache.

```bash
otool -l binary
jtool2 -E binary
```

**Expected:** Binary metadata.

### 2. Recover symbols

Use class-dump/Swift demangling, ida_kernelcache, and dyld cache extraction.

**Expected:** Named classes/functions.

### 3. Handle PAC/obfuscation

Patch PAC instructions or use emulation; resolve indirect calls.

**Expected:** Readable control flow.

### 4. Analyze the check

Trace the flag-checking code and reconstruct the expected input.

**Expected:** Flag/secret.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
