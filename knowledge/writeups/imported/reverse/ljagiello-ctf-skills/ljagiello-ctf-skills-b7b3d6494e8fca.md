# CTF Reverse - Radare2 Scripting and r2pipe Automation - Script-safe config and stderr noise

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F613474B079893CE`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/radare2-r2pipe.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/radare2-r2pipe.md#when-to-script-radare2
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

r2ghidra is ABI-locked to the radare2 version, so check that first: the prebuilt r2ghidra-6.2.4-linux-x86-64.zip loads against ABI 152 and refuses on r2 6.2.2 (abi:142) with WARN: ABI mismatch: Expect 142 vs 152 from '.../core_ghidra.so' followed by the usual You need to install the plugin with r2pm -ci r2ghidra advice. There is NO r2ghidra-6.2.2-*-linux-x86-64.zip asset (all variants 404); the 6.2.2 tag ships only macos/w64 zips, a generic zip, a tar.xz, and r2ghidra_6.2.2_amd64.deb, all listed at github.com/radareorg/r2ghidra/releases. Pick the asset matching your own r2 version and ABI, not the newest one. The verified install is the version-matched .deb, unpacked without root because dpk

## Concept

r2ghidra is ABI-locked to the radare2 version, so check that first: the prebuilt r2ghidra-6.2.4-linux-x86-64.zip loads against ABI 152 and refuses on r2 6.2.2 (abi:142) with WARN: ABI mismatch: Expect 142 vs 152 from '.../core_ghidra.so' followed by the usual You need to install the plugin with r2pm -ci r2ghidra advice. There is NO r2ghidra-6.2.2-*-linux-x86-64.zip asset (all variants 404); the 6.2.2 tag ships only macos/w64 zips, a generic zip, a tar.xz, and r2ghidra_6.2.2_amd64.deb, all listed at github.com/radareorg/r2ghidra/releases. Pick the asset matching your own r2 version and ABI, not the newest one. The verified install is the version-matched .deb, unpacked without root because dpk

## Objective

Apply the documented Batch mode without an interactive shell technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Radare2 is an automation backend, not just an interactive disassembler: every command runs headless via -c, and the JSON command family (aflj, pdfj, axtj, ...) turns its analysis i
- When to script radare2
- Reach for -c one-liners when you need one answer from a binary (function count, a byte window, a decompile) without sitting at the prompt. Analysis is not automatic: functions do n
- Batch mode without an interactive shell
- Reach for batch patching to force a branch, neuter a check, or NOP an anti-debug trap. The working form is r2 -w -q -c 'wx @ ' FILE. Every flag must PRECEDE the filename: r2 -q -c
- Patching bytes with wx in batch mode
- r2ghidra is ABI-locked to the radare2 version, so check that first: the prebuilt r2ghidra-6.2.4-linux-x86-64.zip loads against ABI 152 and refuses on r2 6.2.2 (abi:142) with WARN:
- Decompiling in place with r2ghidra
- ESIL emulates one function in-process with no debugger and no unicorn — enough to run a self-contained transform loop and read the result out of a scratch buffer. It is the fastest
- Emulating a single function with ESIL
- dcs on a -d session entered an unbounded SIGSEGV loop producing 1.88M lines / 80.7 MB in 60 seconds. Use db + dc + dr rip only.
- r2pipe session lifecycle
- On r2pipe 1.9.8 cmdj() and cmdJ() differ, so pick cmdj() always. cmdj() returns plain dicts; cmdJ() parses through collections.namedtuple("X", d.keys(), rename=True), which mangles
- Parsing r2 JSON output with cmdj
- axt means "references TO an address" — the CALLERS, not the callees (a common wrong assumption; axff @ gives the callees OF a function and axf @ the refs from one instruction). Tha
- Mapping checkers with xrefs and aflj
- Two conventions keep r2 output parseable. First, discard stderr on every invocation: r2 writes WARN: Relocs has not been applied... and analysis INFO: lines there, so 2>/dev/null i
- Script-safe config and stderr noise

## Tools

python, radare2, file, ghidra

## Phases

### analysis: Recognize Script-safe config and stderr noise

Two conventions keep r2 output parseable. First, discard stderr on every invocation: r2 writes WARN: Relocs has not been applied... and analysis INFO: lines there, so 2>/dev/null in the shell (or capture_output=True in subprocess) is the default. Second, pin color off explicitly — e scr.color=1 yields 18 ANSI escapes in afl output, e scr.color=0 yields 0, and while r2pipe already runs -q0 (which defaults scr.color to 0), setting it yourself is the safe guarantee. For long analyses, e anal.timeout stops analysis after N seconds (default '0' = no timeout) and round-trips:

### exploitation: Script-safe config and stderr noise

Apply the documented script-safe config and stderr noise technique with challenge-specific parameters and inspect the result.

```bash
r2 -q -A -c 'afl' FILE 2>/dev/null

r2 -q -c 'e scr.color=0' -c 'afl' FILE 2>/dev/null            # 0 ANSI escapes (scr.color=1 -> 18)

r2 -q -c 'e anal.timeout=5' -c 'e anal.timeout' FILE 2>/dev/null   # -> '5'
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/radare2-r2pipe.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/radare2-r2pipe.md#when-to-script-radare2
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/radare2-r2pipe.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/radare2-r2pipe.md#batch-mode-without-an-interactive-shell
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/radare2-r2pipe.md#patching-bytes-with-wx-in-batch-mode
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/radare2-r2pipe.md#decompiling-in-place-with-r2ghidra
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/radare2-r2pipe.md#emulating-a-single-function-with-esil
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/radare2-r2pipe.md#r2pipe-session-lifecycle
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/radare2-r2pipe.md#parsing-r2-json-output-with-cmdj
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/radare2-r2pipe.md#mapping-checkers-with-xrefs-and-aflj
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/radare2-r2pipe.md#script-safe-config-and-stderr-noise

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
