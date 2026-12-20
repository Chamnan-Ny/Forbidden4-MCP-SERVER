# warmup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-938D5CF4E4A9366E`
> Repository: p4-team/ctf
> Original path: 2016-03-12-0ctf/warmup/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/warmup/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** 2016 03 12 0 CTF
**Difficulty:** 

## Description

warmup for pwning! Notice: This service is protected by a sandbox, you can only read the flag at /home/warmup/flag We were given small Linux binary:

## Concept

The file is 724 bytes long. For such small files, usual strategy is to start by understanding the code in order to identify vulnerability. We used IDA to disassemble the binary. Soon we identified classic buffer-overflow in subroutine 0x0804815A: The identified vulnerability allows for reading 0x14 bytes after end of buffer. This includes return address from this subroutine that is stored on stack. We didn't find any other vulnerabilities in provided binary.

## Objective

Reproduce the documented solution for warmup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Warmup (pwn, 2p)
- Vulnerability
- Exploitation Approach

## Tools

file

## Phases

### analysis: Warmup (pwn, 2p)

warmup for pwning! Notice: This service is protected by a sandbox, you can only read the flag at /home/warmup/flag We were given small Linux binary:

Documented artifact:
warmup: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), statically linked, BuildID[sha1]=c1791030f336fcc9cda1da8dc3a3f8a70d930a11, stripped

### analysis: Vulnerability

The file is 724 bytes long. For such small files, usual strategy is to start by understanding the code in order to identify vulnerability. We used IDA to disassemble the binary. Soon we identified classic buffer-overflow in subroutine 0x0804815A: The identified vulnerability allows for reading 0x14 bytes after end of buffer. This includes return address from this subroutine that is stored on stack. We didn't find any other vulnerabilities in provided binary.

Documented artifact:
.text:0804815A read_user_data  proc near               ; CODE XREF: start+2Bp
.text:0804815A
.text:0804815A fd              = dword ptr -30h
.text:0804815A addr            = dword ptr -2Ch
.text:0804815A len             = dword ptr -28h
.text:0804815A buffer          = byte ptr -20h
.text:0804815A
.text:0804815A                 sub     esp, 30h
.text:0804815D                 mov     [esp+30h+fd], 0 ; fd
.text:08048164                 lea     eax, [esp+30h+buffer]
.text:08048168                 mov     [esp+30h+addr], eax ; addr
.text:0804816C                 mov     [esp+30h+len], 34h ; len
.text:0804816C                                         ; VULNERABILITY: len > sizeof(buffer)
.text:08048174                 call    sys_read
.text:08048179                 mov     [esp+30h+fd], 1 ; fd
.text:08048180                 mov     [esp+30h+addr], offset aGoodLuck ; "Good Luck!\n"
.text:08048188                 mov     [esp+30h+len], 0Bh ; len
.text:08048190                 call    sys_write
.text:08048195

**Expected:** return address from this subroutine that is stored on stack.

### exploitation: Exploitation Approach

We started the binary and captured process memory map of the process when vulnerable function is executing: It looks as we don't have any WRITE+EXECUTE pages. Repeating this second time shows that locations other than binary itself are randomized. For such cases, typical approach is by using gadgets that may be present in the binary itself.

```bash
# cat /proc/[PID]/maps
08048000-08049000 r-xp 00000000 00:13 924601                             /root/ctf/warmup/fix
08049000-0804a000 rw-p 00000000 00:13 924601                             /root/ctf/warmup/fix
f77ce000-f77d0000 r--p 00000000 00:00 0                                  [vvar]
f77d0000-f77d1000 r-xp 00000000 00:00 0                                  [vdso]
ffe1b000-ffe3c000 rw-p 00000000 00:00 0                                  [stack]
```

**Expected:** shows that locations other than binary itself are randomized.

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-12-0ctf/warmup/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/warmup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
