# pewpew — R3CTF 2026 (pwn) Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-65DF89C843AF675A`
> Repository: hax1ng/r3ctf-2026-writeups
> Original path: pwn/pewpew.md
> Source: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/pwn/pewpew.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

The server is a little "spaceship control" text menu. It has a bug: it hands out a menu option that lets you keep poking at a chunk of memory *after* that memory has already been thrown away and reused for something else (a classic use-after-free). By carefully controlling what that reused memory contains, we can trick the program into treating attacker-supplied data as a list of function pointers — and eventually hand us the ability to run whatever code we want. The hard part wasn't getting code execution. It was answering a dumb-sounding question: "where is flag.txt, exactly?" The program runs from a randomly-named temporary folder that changes every single time you connect, and the flag l

## Concept

The server is a little "spaceship control" text menu. It has a bug: it hands out a menu option that lets you keep poking at a chunk of memory *after* that memory has already been thrown away and reused for something else (a classic use-after-free). By carefully controlling what that reused memory contains, we can trick the program into treating attacker-supplied data as a list of function pointers — and eventually hand us the ability to run whatever code we want. The hard part wasn't getting code execution. It was answering a dumb-sounding question: "where is flag.txt, exactly?" The program runs from a randomly-named temporary folder that changes every single time you connect, and the flag l

## Objective

Reproduce the documented solution for pewpew — R3CTF 2026 (pwn) Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The real problem: *where is flag.txt?
- Walking Windows' own bookkeeping to find the folder
- Result
- TL;DR chain

## Tools

netcat, python, pwntools, strings, file

## Phases

### flag_recovery: The real problem: *where is flag.txt?*

To open a file with the low-level NtOpenFile, you need the full NT path. So — what's the current directory? First surprise: the normal way to ask, GetCurrentDirectoryA, crashes through our ROP pivot. (It's a heavy Win32 API with a deep internal call tree; something in there doesn't like being called from our improvised stack.) But the lightweight syscall stubs in ntdll — the thin functions that just drop into the kernel — work perfectly. So the rule became: *stick to Nt* syscall functions.* I us

**Expected:** \Device\HarddiskVolume4\Users\PEWPEW~1\AppData\Local\Temp\1\pewpew_njcb15rh\pewpew_ce525f9b90f8564d.exe

### analysis: Walking Windows' own bookkeeping to find the folder

Every Windows process has an internal structure chain that knows its current directory: That last item is the key: an already-open handle to the current directory. If I can grab it, I don't need the path string at all — I can just ask to open "flag.txt" *relative to that directory handle*. No string surgery, no guessing. The catch is that walking this chain means following pointers, and my ROP gadgets can copy a value from memory into the *next function call's argument slot* only 8 bytes at a ti

Documented artifact:
PEB  →  ProcessParameters  →  CurrentDirectory  →  { the path string, and a HANDLE to that directory }

### analysis: Result

Third try — comfortably inside the 10-try budget. The only randomness left is the ~1-in-3 heap-reuse and the occasional bad-byte reconnect.

**Expected:** === try 3 len=512 ===
b'<REDACTED_FLAG>\r\n\x00\x00...'
[+++] FLAG

### analysis: TL;DR chain

Flag: <REDACTED_FLAG> Key insight of the whole challenge: don't spawn a shell (the child won't inherit the socket) — read the file yourself, and since the process runs from a randomized temp folder, grab the current-directory handle out of the PEB and open the flag relative to it, all in one shot.*

Documented artifact:
UAF (launch pilot, reuse chunk with empty scout)
  → leak EXE base + heap addr (view residual pilot)
  → firmware "tap-scan" arbitrary read → leak ntdll + kernel32 bases
  → "readline" arbitrary write lays down a fake CONTEXT + ROP chain
  → NtContinue loads registers + pivots stack into the ROP chain:
       NtQueryInformationProcess  → PEB
       NtReadVirtualMemory  ×3     → PEB → Params → CurrentDirectory HANDLE
       (handle written into OBJECT_ATTRIBUTES.RootDirectory)
       NtOpenFile("flag.txt", relative to that handle)
       NtReadFile
       WriteFile-wrapper  → flag out through pewpew's own socket

## Failed Approaches / Negative Results

- WinExec is asynchronous — it launches the child and returns immediately, so the parent instantly crashes on the garbage return address, closing the socket *before* cmd can print anything. I patched that with an infinite-loop "keep the parent alive" gadget…
- …and it *still* returned nothing, because the child cmd process doesn't inherit our socket as its output. So even a perfect type flag.txt writes into the void.

## Source

- Repository: `hax1ng/r3ctf-2026-writeups`
- Path: `pwn/pewpew.md`
- Commit: `9fba9f3c4edbdf007c3b05ae0144795728fbf69e`
- URL: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/pwn/pewpew.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
