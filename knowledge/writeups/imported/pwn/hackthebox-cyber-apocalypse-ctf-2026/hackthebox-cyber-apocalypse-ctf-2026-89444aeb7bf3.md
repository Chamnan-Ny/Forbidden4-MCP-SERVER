# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91E43DF1FB1AC063`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: pwn/Words From the Past/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/pwn/Words%20From%20the%20Past/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Words From the Past 9th May 2026 Prepared By: w3th4nds Challenge Author(s): w3th4nds Difficulty: Hard Classification: Official

## Concept

Words From the Past 9th May 2026 Prepared By: w3th4nds Challenge Author(s): w3th4nds Difficulty: Hard Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Intermediate shellcoding and x86-64 instruction encoding.
- Understanding of mmap hint behavior and MAP_FIXED.
- Deep familiarity with one_gadget constraint analysis — not just running the tool, but understanding which constraints are satisfied by the target's runtime register and stack state
- Awareness of x86-64 stack alignment requirements for library functions.
- Ability to bypass or account for basic anti-debugging measures (TracerPid, timing checks, LD_PRELOAD).

## Tools

socat, python, gdb, checksec, objdump, strings, file, ghidra, strace

## Phases

### analysis: `file` and `checksec`

Key observations: Stripped: No symbols. Function names must be recovered manually. PIE: Base address is randomized per execution. Bundled glibc: The interpreter and RUNPATH point to ./glibc/, so we know the exact libc version.

```bash
file challenge/words_from_the_past
challenge/words_from_the_past: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter ./glibc/ld-linux-x86-64.so.2, stripped
```

### analysis: `strings`

These strings tell us exactly what protections exist: Anti-debug (TracerPid, timing). Encoding filter. Breakpoint scan. Instruction validation. A parser for /proc/self/maps.

```bash
strings -t x challenge/words_from_the_past | grep -E "Garran|Preload|Debugger|Timing|Breakpoint|Invalid|Encoding|Failed|libc base"
   201c  Preload detected!
   204d  Debugger detected!
   2060  Timing anomaly detected!
   2079  Encoding violation detected!
   2096  Breakpoint detected!
   20ab  Invalid instruction!
   20d0  Failed to open maps!
   20f4  libc base not found!
   2fe0  [Garran Voss] Rin.. You know what to do... Precise moves, keep it fast and lethal..
```

### analysis: Running the binary

If you type 5 characters and press Enter, the program either exits silently or prints the banner again and waits. This hints at a re-entry mechanism.

```bash
./challenge/words_from_the_past

[Garran Voss] Rin.. You know what to do... Precise moves, keep it fast and lethal..
```

### recon: Step 2 — Dynamic Reconnaissance with `strace`

This is the fastest way to map the binary's behavior. Because the binary forks, we use strace -f. We also filter to reduce noise. Even strace triggers the TracerPid check (because strace itself uses ptrace). This is expected and actually confirms the anti-debug logic. The trace still reveals critical facts before the exit: 1. Fork once: Parent waits, child continues. 2. prctl(PR_SET_DUMPABLE, 0): Disables core dumps. 3. mmap(..., RWX): An executable page is mapped. 4. read(0, page, 5): Exactly 5

```bash
echo -n 'AAAAA' | strace -f -e trace=fork,wait4,mmap,read,openat,getpid,prctl,write,exit_group ./challenge/words_from_the_past
...
strace: Process 28120 attached
[pid 28119] wait4(28120,  
[pid 28120] prctl(PR_SET_DUMPABLE, SUID_DUMP_DISABLE) = 0
[pid 28120] mmap(0x..., 4096, PROT_READ|PROT_WRITE|PROT_EXEC, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0) = 0x...
[pid 28120] read(0, 0x..., 5)  = 5
[pid 28120] openat(AT_FDCWD, "/proc/self/status", O_RDONLY) = 3
[pid 28120] read(3, ...) = ...
[pid 28120] write(1, "Debugger detected!\n", 18) = 18
[pid 28120] exit_group(1)               = ?
```

**Expected:** reveals critical facts before the exit: 1.

### exfiltration: Method A: `objdump` + manual RIP-relative math

Find the virtual address of the .rodata section and the string offset: The "Garran Voss" string is at file offset 0x2fe0, which corresponds to virtual address base + 0x2fe0 (because .rodata file offset and vaddr align). Now search .text for lea rdi, [rip+...] instructions that reference this string. On x86-64, lea rdi, [rip+rel32] is encoded as 48 8d 3d XX XX XX XX (7 bytes). We scan for these sequences and compute the target: The first result (file offset 0x11a8 -> target 0x16d5) is the lea ins

```bash
readelf -S challenge/words_from_the_past | grep -E "\.rodata|\.text"
  [15] .text             PROGBITS         0000000000001190  00001190
  [17] .rodata           PROGBITS         0000000000002000  00002000
```

### exfiltration: Method A: `objdump` + manual RIP-relative math (command 2)

Find the virtual address of the .rodata section and the string offset: The "Garran Voss" string is at file offset 0x2fe0, which corresponds to virtual address base + 0x2fe0 (because .rodata file offset and vaddr align). Now search .text for lea rdi, [rip+...] instructions that reference this string. On x86-64, lea rdi, [rip+rel32] is encoded as 48 8d 3d XX XX XX XX (7 bytes). We scan for these sequences and compute the target: The first result (file offset 0x11a8 -> target 0x16d5) is the lea ins

```bash
python3 -c "
import struct
with open('challenge/words_from_the_past','rb') as f:
    data = f.read()
off = 0
while True:
    off = data.find(b'\x48\x8d\x3d', off)
    if off == -1: break
    rel = struct.unpack(' target {target:x}')
    off += 1
"
Found lea at file offset 11a8 -> target 16d5
Found lea at file offset 11c0 -> target 5010
Found lea at file offset 11f0 -> target 5010
```

### analysis: Step 4 — Disassembling `main` and identifying the check functions

With main at 0x16d5, we dump its body: The output (stripped labels, but with our annotations) looks like this: From this disassembly we can label five critical internal functions:

```bash
objdump -d -M intel --start-address=0x16d5 --stop-address=0x18c0 challenge/words_from_the_past
```

### analysis: Step 4 — Disassembling `main` and identifying the check functions (command 2)

With main at 0x16d5, we dump its body: The output (stripped labels, but with our annotations) looks like this: From this disassembly we can label five critical internal functions:

```asm
00000000000016d5 :
    16d5:   55                      push   rbp
    16d6:   48 89 e5                mov    rbp,rsp
    16d9:   41 54                   push   r12
    16db:   53                      push   rbx
    16dc:   48 83 ec 30             sub    rsp,0x30
    ...
    16ea:   e8 71 f9 ff ff          call   1060           ; prints banner
    ...
    1721:   e8 3a fa ff ff          call   1160           ; fork()
    ...
    175c:   e8 7f f9 ff ff          call   10e0          ; prctl(PR_SET_DUMPABLE, 0)
    ...
    1772:   lea    rax,[rip+...]    ; stage 0: hint = main + 0x10000
    ...
    1793:   e8 06 fe ff ff          call   159e                     ; find_libc_base()
    179c:   e8 cf f8 ff ff          call   1070 
    17a3:   83 e0 07                and    eax,0x7
    17a6:   48 05 00 10 00 00       add    rax,0x1000
    17ac:   48 c1 e0 0c             shl    rax,0xc                  ; offset = 0x1000000 + (pid&7)*0x1000
    ...
    17f4:   e8 a7 f8 ff ff          call   10a0           ; mmap page
    ...
    182e:   e8 8d f8 ff ff          call   10c0           ; read(0, page, 5)
    ...
    1846:   e8 4a fa ff ff          call   1295                     ; check_debug()
    184b:   48 8b 45 e8             mov    rax,QWORD PTR [rbp-0x18]
    184f:   48 89 c7                mov    rdi,rax
    1852:   e8 5a fc ff ff          call   14b1                     ; check_encoding()
    1857:   48 8b 45 e8             mov    rax,QWORD PTR [rbp-0x18]
    185b:   48 89 c7                mov    rdi,rax
    185e:   e8 b2 fc ff ff          call   1515                     ; check_breakpoints()
    1863:   0f b6 55 c3             movzx  edx,BYTE PTR [rbp-0x3d]
    1867:   48 8b 45 e8             mov    rax,QWORD PTR [rbp-0x18]
    186b:   89 d6                   mov    esi,edx
    186d:   48 89 c7                mov    rdi,rax
    1870:   e8 f0 fc ff ff          call   1565                     ; check_instruction()
    1875:   e8 cb fb ff ff          call   1445                     ; check_timing_final()
    ...
    18b7:   ff e2                   jmp    rdx                      ; jump to payload
```

### analysis: Inside `check_debug` (`0x1295`)

Key assembly:

```bash
objdump -d -M intel --start-address=0x1295 --stop-address=0x1340 challenge/words_from_the_past
```

### analysis: Inside `check_debug` (`0x1295`) (command 2)

Key assembly:

```asm
12b9:   call   1030         ; getenv("LD_PRELOAD")
    12cd:   call   1030         ; getenv("LD_AUDIT")
    12e1:   call   1060           ; "Preload detected!"
    12eb:   call   1150 
    ...
    1304:   call   1120          ; fopen("/proc/self/status","r")
    1339:   call   1040        ; strncmp(line, "TracerPid:", 10)
    1350:   call   1140           ; atoi(...)
    ...
    127d:   rdtsc
    ...
    127d:   rdtsc                           ; second rdtsc
    ...
    12eb:   call   1150           ; "Debugger detected!"
```

### analysis: Inside `check_instruction` (`0x1565`)

The expected argument is 0xE8 on the first call and 0xE9 on the second.

```asm
157a:   movzx  eax,BYTE PTR [rax]       ; load p[0]
    157d:   cmp    BYTE PTR [rbp-0xc],al    ; compare with expected argument
    1580:   je     159b                     ; ok
    158c:   call   1060           ; "Invalid instruction!"
    1596:   call   1150
```

### analysis: Following the fork

Without set follow-fork-mode child, GDB traces the parent process, which simply waits and exits.

```bash
gdb ./challenge/words_from_the_past
(gdb) set follow-fork-mode child
(gdb) set detach-on-fork off
(gdb) run
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `pwn/Words From the Past/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/pwn/Words%20From%20the%20Past/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
