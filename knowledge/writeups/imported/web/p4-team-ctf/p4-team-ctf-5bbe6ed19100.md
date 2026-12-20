# Sensors (pwn)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D42510533C667CF3`
> Repository: p4-team/ctf
> Original path: 2017-02-12-bsidessf/sensors/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-02-12-bsidessf/sensors/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** 2017 02 12 Bsidessf
**Difficulty:** 

## Description

Public 2017 02 12 bsidessf write-up for Sensors (pwn).

## Concept

Public 2017 02 12 bsidessf write-up for Sensors (pwn).

## Objective

Reproduce the documented solution for Sensors (pwn) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```asm
00000000004015da         mov        r8d, 0x404192                               ; "sensors/%s.cfg", argument #5 for method j___snprintf_chk
00000000004015e0         mov        ecx, 0x80                                   ; argument #4 for method j___snprintf_chk
00000000004015e5         mov        edx, 0x1                                    ; argument #3 for method j___snprintf_chk
00000000004015ea         mov        esi, 0x80                                   ; argument #2 for method j___snprintf_chk
00000000004015ef         xor        eax, eax
00000000004015f1         call       j___snprintf_chk
00000000004015f6         lea        rdi, qword [ss:rsp+0x1a8+var_190]           ; argument "s1" for method j_strcspn
00000000004015fb         mov        esi, 0x4044b4                               ; argument "s2" for method j_strcspn
0000000000401600         call       j_strcspn
0000000000401605         lea        rdi, qword [ss:rsp+0x1a8+var_190]           ; argument "filename" for method j_fopen
000000000040160a         mov        esi, 0x4044cc                               ; argument "mode" for method j_fopen
000000000040160f         mov        byte [ss:rsp+rax+0x1a8+var_190], 0x0
0000000000401614         call       j_fopen
0000000000401619         test       rax, rax
000000000040161c         mov        rbx, rax
000000000040161f         jne        0x401641
;
0000000000401641         lea        rdi, qword [ss:rsp+0x1a8+var_110]           ; argument "str" for method j_fgets, XREF=loadSensorConfig+146
0000000000401649         mov        rdx, rax                                    ; argument "stream" for method j_fgets
000000000040164c         mov        esi, 0x100                                  ; argument "size" for method j_fgets
0000000000401651         call       j_fgets
0000000000401656         test       rax, rax
0000000000401659         mov        rdi, rbx
000000000040165c         jne        0x401665
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```asm
000000000040168c         mov        edi, 0x190                                  ; argument #1 for method cgiHeaderStatus
0000000000401691         call       cgiHeaderStatus
0000000000401696         lea        rsi, qword [ss:rsp+0x1a8+var_110]           ; argument #2 for method debug_printf
000000000040169e         mov        edi, 0x4041e8                               ; "Invalid configuration:\\n%s\\n", argument #1 for method debug_printf
00000000004016a3         xor        eax, eax
00000000004016a5         call       debug_printf
00000000004016aa         jmp        0x40163c
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```asm
00000000004015f6         lea        rdi, qword [ss:rsp+0x1a8+var_190]           ; argument "s1" for method j_strcspn
00000000004015fb         mov        esi, 0x4044b4                               ; argument "s2" for method j_strcspn
0000000000401600         call       j_strcspn
0000000000401605         lea        rdi, qword [ss:rsp+0x1a8+var_190]           ; argument "filename" for method j_fopen
000000000040160a         mov        esi, 0x4044cc                               ; argument "mode" for method j_fopen
000000000040160f         mov        byte [ss:rsp+rax+0x1a8+var_190], 0x0
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```asm
00000000004044b4         dd         '\x0d\x0a\x00w'
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```asm
00000000004015da         mov        r8d, 0x404192                               ; "sensors/%s.cfg", argument #5 for method j___snprintf_chk
00000000004015e0         mov        ecx, 0x80                                   ; argument #4 for method j___snprintf_chk
00000000004015e5         mov        edx, 0x1                                    ; argument #3 for method j___snprintf_chk
00000000004015ea         mov        esi, 0x80                                   ; argument #2 for method j___snprintf_chk
00000000004015ef         xor        eax, eax
00000000004015f1         call       j___snprintf_chk
00000000004015f6         lea        rdi, qword [ss:rsp+0x1a8+var_190]           ; argument "s1" for method j_strcspn
00000000004015fb         mov        esi, 0x4044b4                               ; argument "s2" for method j_strcspn
0000000000401600         call       j_strcspn
0000000000401605         lea        rdi, qword [ss:rsp+0x1a8+var_190]           ; argument "filename" for method j_fopen
000000000040160a         mov        esi, 0x4044cc                               ; argument "mode" for method j_fopen
000000000040160f         mov        byte [ss:rsp+rax+0x1a8+var_190], 0x0
0000000000401614         call       j_fopen
0000000000401619         test       rax, rax
000000000040161c         mov        rbx, rax
000000000040161f         jne        0x401641
;
0000000000401641         lea        rdi, qword [ss:rsp+0x1a8+var_110]           ; argument "str" for method j_fgets, XREF=loadSensorConfig+146
0000000000401649         mov        rdx, rax                                    ; argument "stream" for method j_fgets
000000000040164c         mov        esi, 0x100                                  ; argument "size" for method j_fgets
0000000000401651         call       j_fgets
0000000000401656         test       rax, rax
0000000000401659         mov        rdi, rbx
000000000040165c         jne        0x401665
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```asm
000000000040168c         mov        edi, 0x190                                  ; argument #1 for method cgiHeaderStatus
0000000000401691         call       cgiHeaderStatus
0000000000401696         lea        rsi, qword [ss:rsp+0x1a8+var_110]           ; argument #2 for method debug_printf
000000000040169e         mov        edi, 0x4041e8                               ; "Invalid configuration:\\n%s\\n", argument #1 for method debug_printf
00000000004016a3         xor        eax, eax
00000000004016a5         call       debug_printf
00000000004016aa         jmp        0x40163c
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-02-12-bsidessf/sensors/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-02-12-bsidessf/sensors/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
