# CTF Pwn - Format String Exploitation - Null-Byte Address Fragmentation in Small Buffers (FireShell 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-18253BF728E8DC6F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/format-string.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#format-string-basics
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Objective-C's NSLog and related functions support the %@ format specifier, which calls objc_msg_lookup(rdi, ...) treating the corresponding stack value as an Objective-C object pointer. Control the stack value pointed to by %N$@ to control rdi. Analysis of objc_msg_lookup reveals a call rax gadget reachable with crafted conditions, enabling one-shot execution.

## Concept

Objective-C's NSLog and related functions support the %@ format specifier, which calls objc_msg_lookup(rdi, ...) treating the corresponding stack value as an Objective-C object pointer. Control the stack value pointed to by %N$@ to control rdi. Analysis of objc_msg_lookup reveals a call rax gadget reachable with crafted conditions, enabling one-shot execution.

## Objective

Apply the documented Format String .fini array Loop for Multi-Stage Exploitation (Codegate 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Leak stack: %p.%p.%p.%p.%p.%p Leak specific offset: %7$p Write value: %n (4-byte), %hn (2-byte), %hhn (1-byte), %lln (8-byte) GOT overwrite for code execution
- Format String Basics
- (conceptual): Compute widths: After writing target_addr with %n, the printed count is C. To write low 2 bytes W with %hn, print: delta = (W - (C % 65536)) mod 65536
- Argument Retargeting (Non-Positional %n Trick)
- 0x...00) Find saved RBP (offset ~40, stack address) Find return address (offset ~41-43, code pointer)
- Blind Pwn (No Binary Provided)
- (Cvexec): filter_string() strips % but skippable with %%%p.
- Format String with Filter Bypass
- (My Little Pwny): Format string vulnerability to leak canary and PIE base, then buffer overflow.
- Format String Canary + PIE Leak
- (Notetaker, PascalCTF 2026): Full RELRO + No PIE + format string vulnerability. Can't overwrite GOT, but free_hook is writable.
- free hook Overwrite via Format String (glibc < 2.34)
- When to use: GOT addresses contain bad bytes (e.g., 0x0a with fgets), making direct GOT overwrite impossible. Requires .rela.plt and .dynsym in writable memory.
- rela.plt / .dynsym Patching
- (Small Blind): Poker/card game where player name is vulnerable to format string. Stack contains pointers to game state variables (player chips, dealer chips). Write arbitrary value
- Format String for Game State Manipulation (UTCTF 2026)
- (EBP): Format string buffer is in .bss (fixed address) rather than on the stack. Classic %n arbitrary-write requires attacker addresses on the stack, which is impossible with .bss
- Format String Saved EBP Overwrite for .bss Pivot (PlaidCTF 2015)
- (nanana): When a stack canary is corrupted, glibc's stack_chk_fail prints: * stack smashing detected *: terminated. Since argv[0] is a pointer stored on the stack, overwriting it w
- argv[0] Overwrite for Stack Smash Info Leak (HITCON CTF 2015)
- When no GOT function is called after printf(), chain multiple format string writes across re-executions by overwriting .fini_array with main():
- Format String .fini array Loop for Multi-Stage Exploitation (Codegate 2016)
- printf_chk() blocks %n writes and direct parameter access (%123$p). Bypass by chaining sequential %p specifiers to reach the desired stack offset.
- printf chk Bypass with Sequential %p (VolgaCTF 2017)
- When a format string vulnerability is followed immediately by exit(0), combine address leak and GOT overwrite in a single printf invocation.
- Leak + GOT Overwrite in Single printf Call (picoCTF 2017)
- Objective-C's NSLog and related functions support the %@ format specifier, which calls objc_msg_lookup(rdi, ...) treating the corresponding stack value as an Objective-C object poi
- Objective-C %@ Format Specifier Exploitation (SHA2017)
- Binary filters format string input by checking that each character up to strlen(input)+1 is lowercase. However, the strlen() result is cast to int8_t: at input length 255, (int8_t)
- strlen Integer Truncation Bypass (ASIS CTF Finals 2017)
- Exploit glibc's internal printf dispatch tables to turn a buffer overflow into an information leak without needing a format string vulnerability. When printf_function_table is non-
- printf function table Overwrite via Buffer Overflow (34C3 CTF 2017)
- When scanf's format string (e.g., "%30s") is stored on the stack adjacent to the user input buffer rather than in .rodata, the first input can overflow into the format specifier it
- scanf Format String on Stack Overwrite (TUCTF 2017)
- A "ROT13 encryption service" applies ROT13 to user input before passing it to printf. Leak addresses and build format string payloads, but ROT13-encode them first so they survive t
- Format String Exploit Through ROT13 Encoding (SunshineCTF 2018)
- A PIE-compiled HTTP server logs the User-Agent header with printf(ua). No other info-leak primitives exist, but the stack canary and PIE base both sit near the logging frame. One r
- Format String in HTTP User-Agent for PIE Leak (X-MAS CTF 2018)
- The vulnerable buffer is 16 bytes, so a typical fmtstr_payload(offset=..., writes={addr: val}) fails because printf stops at the first null byte in addr. Work around it by placing
- Null-Byte Address Fragmentation in Small Buffers (FireShell 2019)

## Tools

python, pwntools, strings, netcat

## Phases

### analysis: Recognize Null-Byte Address Fragmentation in Small Buffers (FireShell 2019)

The vulnerable buffer is 16 bytes, so a typical fmtstr_payload(offset=..., writes={addr: val}) fails because printf stops at the first null byte in addr. Work around it by placing the format specifier *first* and the target address *last* in the buffer — printf consumes the format bytes before it hits the null.

### exploitation: Null-Byte Address Fragmentation in Small Buffers (FireShell 2019)

Apply the documented null-byte address fragmentation in small buffers (fireshell 2019) technique with challenge-specific parameters and inspect the result.

```python
fmtstr = b"%9x%11$n" + b"\x20\x20\x60\x00\x00\x00\x00\x00"
# printf processes %9x%11$n using the address at offset 11 (the trailing 8 bytes)
# Writes 0x9 (from %9x count) to *0x602020
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/format-string.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#format-string-basics
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#argument-retargeting-non-positional-n-trick
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#blind-pwn-no-binary-provided
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#format-string-with-filter-bypass
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#format-string-canary-pie-leak
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#free-hook-overwrite-via-format-string-glibc-234
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#relaplt-dynsym-patching
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#format-string-for-game-state-manipulation-utctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#format-string-saved-ebp-overwrite-for-bss-pivot-plaidctf-2015
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#argv0-overwrite-for-stack-smash-info-leak-hitcon-ctf-2015
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#format-string-fini-array-loop-for-multi-stage-exploitation-codegate-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#printf-chk-bypass-with-sequential-p-volgactf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#leak-got-overwrite-in-single-printf-call-picoctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#objective-c-format-specifier-exploitation-sha2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#strlen-integer-truncation-bypass-asis-ctf-finals-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#printf-function-table-overwrite-via-buffer-overflow-34c3-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#scanf-format-string-on-stack-overwrite-tuctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#format-string-exploit-through-rot13-encoding-sunshinectf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#format-string-in-http-user-agent-for-pie-leak-x-mas-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/format-string.md#null-byte-address-fragmentation-in-small-buffers-fireshell-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
