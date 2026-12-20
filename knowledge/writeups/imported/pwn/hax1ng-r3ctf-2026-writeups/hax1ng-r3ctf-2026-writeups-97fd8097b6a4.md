# BabyCOM — R3CTF 2026 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF66436D0ACF8342`
> Repository: hax1ng/r3ctf-2026-writeups
> Original path: pwn/BabyCOM.md
> Source: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/pwn/BabyCOM.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

A Windows service running as SYSTEM (the all‑powerful account) hands out the contents of a config file to anyone who asks — including a lowly hacker user — if you give it the "wrong version number". The catch: the config file is boring (1.0.0), and the *real* prize (the flag) lives on a raw disk that only SYSTEM can read. The intended trick is not to plant a symlink (you can't — the folder is locked) and not to pop a full SYSTEM shell with ROP. Instead you abuse a tiny timing bug (a "race condition") between two of the service's functions to trick it into doing a single out‑of‑bounds memory write. You use that one write to reach into the service's own memory and change the string C:\ProgramD

## Concept

A Windows service running as SYSTEM (the all‑powerful account) hands out the contents of a config file to anyone who asks — including a lowly hacker user — if you give it the "wrong version number". The catch: the config file is boring (1.0.0), and the *real* prize (the flag) lives on a raw disk that only SYSTEM can read. The intended trick is not to plant a symlink (you can't — the folder is locked) and not to pop a full SYSTEM shell with ROP. Instead you abuse a tiny timing bug (a "race condition") between two of the service's functions to trick it into doing a single out‑of‑bounds memory write. You use that one write to reach into the service's own memory and change the string C:\ProgramD

## Objective

Reproduce the documented solution for BabyCOM — R3CTF 2026 Writeup and recover the flag.

## Prerequisites

- We're given a handful of files: vaultsvc.exe — a Windows service (runs in the background as LocalSystem). vaultsvc_ps.dll — a "proxy/stub" DLL, the plumbing that lets other programs call the service. vaultsvc.idl / .tlb — the contract: the list of functions the service exposes. babycom.qcow2 — a full disk image of the target machine (for offline poking). The service speaks COM (Component Object Mo

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The obvious path — and why it's a dead end
- 4. The real bug — a race condition in the "vault" functions
- 6. Putting it together
- 7. The flag

## Tools

python, file

## Phases

### analysis: 3. The obvious path — and why it's a dead end

The classic Windows move is a symlink: replace Version.txt with a link that points at \\.\PhysicalDrive1. But: Creating a file symlink needs a special privilege (SeCreateSymbolicLinkPrivilege) that our hacker user doesn't have. The folder C:\ProgramData\Vault is locked down to SYSTEM + Administrators only (verified by reading the disk image's NTFS permissions offline with the dissect toolkit, and again live on the box). hacker can't create, delete, rename, or even list files in it. The junction/

Documented artifact:
whoami /priv   ->  only SeChangeNotifyPrivilege, SeIncreaseWorkingSetPrivilege  (basically nothing)
icacls C:\ProgramData\Vault  ->  Access is denied
open \\.\PhysicalDrive1      ->  Access is denied

### analysis: 4. The real bug — a race condition in the "vault" functions

Time to look at the vault‑building functions. They track sizes by hand across multiple calls, which is a classic breeding ground for bugs. The vault lives in a global table; each slot has: a declaredLen (the promised size, set by StageVault, changeable by ResizeVault) a currentOffset (how much data you've appended) a data buffer CommitVault is where it goes wrong. Simplified, it does this in order: Two problems jump out: 1. The safety check (step 1) and the copy (step 3) are far apart, with slow

Documented artifact:
1. read declaredLen; if declaredLen > 128  ->  reject          (the safety check)
2. open + write a temp "stage" file on disk                    (SLOW — disk I/O)
3. memcpy(declaredLen bytes) into a 264-byte buffer on the stack (the copy)
4. ... only NOW does it grab the lock ...

### analysis: 6. Putting it together

The exploit (written in C#, driven over SSH as hacker) does: 1. Leak the module base via QueryVaultInfo. 2. Loop: 1. Recover the current XOR key (commit a known byte, read it back). 2. Craft the payload: [0x00..0x80] = "\\.\PhysicalDrive1" (UTF‑16) XOR key; [0x80..0x88] = the address of the path string (base + 0x26000). 3. StageVault(len=1) + AppendVaultData(payload). 4. Fire up several background threads spamming ResizeVault(slot, 0x100). 5. Call CommitVault — and hope a ResizeVault lands in th

**Expected:** [+] leaked module base = 0x7FF7DC6B0000
[+] path string addr   = 0x7FF7DC6D6000
[+][+][+] FLAG @ iter 0 key=0xC0 : <REDACTED_FLAG>

### flag_recovery: 7. The flag

The name is the author confirming our approach: the intended solution extracts the flag without code execution — no ROP, no shellcode, no SYSTEM shell. Just one surgical out‑of‑bounds write that turns the service's own "read a config file" feature into "read the secret disk for me."

Documented artifact:
<REDACTED_FLAG>

## Failed Approaches / Negative Results

- Creating a file symlink needs a special privilege (SeCreateSymbolicLinkPrivilege) that our hacker
- The folder C:\ProgramData\Vault is locked down to SYSTEM + Administrators only (verified by
- The junction/\RPC Control trick (the usual way around the privilege requirement) needs a folder in

## Lessons Learned

- Root cause in one sentence: a check‑then‑use race (CommitVault validates a size, does slow I/O, then copies — all before locking; ResizeVault changes that size with no lock at all), turning a size‑validated copy into an attacker‑controlled arbitrary write.

## Source

- Repository: `hax1ng/r3ctf-2026-writeups`
- Path: `pwn/BabyCOM.md`
- Commit: `9fba9f3c4edbdf007c3b05ae0144795728fbf69e`
- URL: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/pwn/BabyCOM.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
