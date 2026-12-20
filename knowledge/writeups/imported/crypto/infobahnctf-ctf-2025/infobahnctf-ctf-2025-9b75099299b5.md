# blinkenlights

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9ECE420DB6DBD90C`
> Repository: infobahnctf/CTF-2025
> Original path: beginner/blinkenlights/README.md
> Source: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/beginner/blinkenlights/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF 2025
**Difficulty:** 

## Description

Public ctf 2025 write-up for blinkenlights.

## Concept

Public ctf 2025 write-up for blinkenlights.

## Objective

Reproduce the documented solution for blinkenlights and recover the flag.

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

```bash
❯ file blinkenlights
blinkenlights: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e6331aad07acb2f9b04bb74400602821d82838db, for GNU/Linux 3.2.0, stripped
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
__int64 __fastcall main(int a1, char **a2, char **a3)
{
  void *dest; // [rsp+10h] [rbp-20h]
  _BYTE buf[5]; // [rsp+23h] [rbp-Dh] BYREF
  unsigned __int64 v6; // [rsp+28h] [rbp-8h]

  v6 = __readfsqword(0x28u);
  pipe(pipedes);
  pipe(dword_1EC268);
  if ( !fork() )
    sub_1469(dword_1EC268, a2); // Child Function
  close(fd);
  close(dword_1EC268[0]);
  read(pipedes[0], buf, 1uLL);
  sub_1867();   // Parent Function
  dest = mmap(0LL, (unsigned int)n, 7, 34, -1, 0LL);
  memcpy(dest, &unk_1EC120, (unsigned int)n);
  ((void (__fastcall *)(void *, void *))dest)(dest, &unk_1EC280);
  return 0LL;
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
void __noreturn sub_1469()  // Child Function
{
  char **v0; // rbx
  size_t v1; // rax
  int v2; // eax
  int optval; // [rsp+0h] [rbp-A0h] BYREF
  socklen_t addr_len; // [rsp+4h] [rbp-9Ch] BYREF
  int i; // [rsp+8h] [rbp-98h]
  int j; // [rsp+Ch] [rbp-94h]
  int k; // [rsp+10h] [rbp-90h]
  int m; // [rsp+14h] [rbp-8Ch]
  int n; // [rsp+18h] [rbp-88h]
  int fd; // [rsp+1Ch] [rbp-84h]
  int v11; // [rsp+20h] [rbp-80h]
  int v12; // [rsp+24h] [rbp-7Ch]
  int v13; // [rsp+28h] [rbp-78h]
  int v14; // [rsp+2Ch] [rbp-74h]
  char *stringp; // [rsp+30h] [rbp-70h] BYREF
  void *ptr; // [rsp+38h] [rbp-68h]
  void *buf; // [rsp+40h] [rbp-60h]
  void *v18; // [rsp+48h] [rbp-58h]
  void *v19; // [rsp+50h] [rbp-50h]
  char *s; // [rsp+58h] [rbp-48h]
  sockaddr addr; // [rsp+60h] [rbp-40h] BYREF
  char v22[5]; // [rsp+7Bh] [rbp-25h] BYREF
  char v23[8]; // [rsp+80h] [rbp-20h] BYREF
  unsigned __int64 v24; // [rsp+88h] [rbp-18h]

  v24 = __readfsqword(0x28u);
  fd = socket(2, 1, 0);
  optval = 1;
  setsockopt(fd, 1, 15, &optval, 4u);
  addr.sa_family = 2;
  *(_DWORD *)&addr.sa_data[2] = 0;
  *(_WORD *)addr.sa_data = htons(0x1435u);
  bind(fd, &addr, 0x10u);
  listen(fd, 3);
  close(pipedes[0]);
  close(dword_1EC26C);
  buf = &unk_2004;
  write(::fd, &unk_2004, 8uLL);
  addr_len = 16;
  v11 = accept(fd, &addr, &addr_len);
  v18 = (void *)"\n";
  v19 = "\x1B[14A\x1B[J";
  v12 = 8;
  for ( i = 0; i <= 13; ++i )
    send(v11, v18, 1uLL, 0);
  v13 = 0;
  stringp = strdup(::s);
  ptr = malloc(8uLL);
  *(_QWORD *)ptr = 0LL;
  for ( j = 1; ; *((_QWORD *)ptr + j - 1) = 0LL )
  {
    s = strsep(&stringp, "\n");
    if ( !s )
      break;
    ptr = realloc(ptr, 8LL * (++j + 1));
    v0 = (char **)((char *)ptr + 8 * j - 16);
    *v0 = strdup(s);
  }
  for ( k = 0; k < j - 1; k += 14 )
  {
    send(v11, v19, v12, 0);
    for ( m = k + 1; m <= k + 13; ++m )
    {
      v1 = strlen(*((const char **)ptr + m));
      v14 = send(v11, *((const void **)ptr + m), v1, 0);
      if ( m != k + 13 )
        send(v11, v18, 1uLL, 0);
    }
    v2 = atoi(*((const char **)ptr + k));
    usleep(67000 * v2);
  }
  read(dword_1EC268[0], v22, 1uLL);
  for ( n = 0; *((_QWORD *)ptr + n); ++n )
    free(*((void **)ptr + n));
  free(ptr);
  do
    read(v11, v23, 1uLL);
  while ( v23[0] != 88 );
  exit(0);
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
unsigned __int64 sub_1867() // Parent Function
{
  unsigned int i; // [rsp+0h] [rbp-30h]
  signed int j; // [rsp+4h] [rbp-2Ch]
  int fd; // [rsp+8h] [rbp-28h]
  int v4; // [rsp+Ch] [rbp-24h]
  struct sockaddr addr; // [rsp+10h] [rbp-20h] BYREF
  __int64 buf; // [rsp+20h] [rbp-10h] BYREF
  unsigned __int64 v7; // [rsp+28h] [rbp-8h]

  v7 = __readfsqword(0x28u);
  fd = socket(2, 1, 0);
  addr.sa_family = 2;
  *(_WORD *)addr.sa_data = htons(0x1435u);
  inet_pton(2, "127.0.0.1", &addr.sa_data[2]);
  connect(fd, &addr, 0x10u);
  buf = 88LL;
  for ( i = 0; i < (unsigned int)n; i += v4 )
  {
    v4 = read(fd, &byte_1EC280[i], (unsigned int)n - i);
    if ( v4 == -1 )
      exit(0);
  }
  send(fd, &buf, 1uLL, 0);
  for ( j = 0; j < (unsigned int)n; ++j )
    byte_1EC120[j] ^= byte_1EC280[j];
  return v7 - __readfsqword(0x28u);
}
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```py
import socket

N = 260

byte_1EC120 = bytes([0x43,0x83,0xFD,0x43,0x83,0xF4,0x62,0x31,0x2B,0x0B,0x0B, 0x8B,0x3E,0x2E,0x1A,0x5A,0x30,0x35,0x09,0xA3,0x0B,0x2B, 0x79,0x79,0x7D,0x65,0x78,0x6E,0x5A,0x60,0x0B,0x55, 0x60,0x03,0x41,0xA4,0xF3,0x7C,0xC8,0xFD,0x31,0x4B, 0x52,0x05,0x0F,0x3B,0xE0,0x11,0xDF,0x4A,0x05,0x7A,0x68, 0xA9,0xC6,0x2F,0x25,0x68,0xE7,0xE1,0x20,0x20,0x20,0x20,0x68, 0xA3,0xD9,0x05,0x5D,0x5B,0x16,0xDD,0x2A,0x4E,0x63,0x47, 0x45,0x01,0xB2,0x80,0xBF,0xA7,0x07,0xC7,0xC8,0x0B,0xF7, 0x2F,0x4F,0x5B,0x0B,0x0B,0x0B,0x21,0x21,0x70,0x68,0x98, 0x19,0x13,0x08,0x4A,0x6D,0x21,0x21,0x21,0x68,0x11,0x24,0x04, 0x68,0x98,0x1C,0x19,0x1F,0x75,0x4B,0x13,0x4E,0x1B,0x70, 0x68,0xC8,0x73,0x21,0x01,0x21,0x06,0x53,0x4A,0x72,0x5A, 0x42,0xB2,0x7B,0x25,0x0E,0x55,0x0D,0x3C,0x5F,0x68,0x1A, 0x42,0xB2,0x69,0x6E,0x66,0x6F,0x62,0x61,0x68,0x6E,0x5A, 0x42,0x92,0xBC,0x79,0xF3,0x80,0x3E,0x5B,0x4A,0x20, 0xD3,0x86,0x55,0x00,0x66,0x96,0x2F,0x2F,0x2F,0x2F,0x2F,0x2F,0x2F,0x21,0x70,0x68, 0x98,0x73,0x48,0x46,0x49,0x55,0x2B,0x21,0x41,0x08,0x71, 0x44,0x64,0x4A,0x21,0x7F,0x4A,0x46,0x1A,0x08,0xC9,0xA6, 0x44,0x2F,0x76,0x21,0x2B,0x1F,0xD1,0x60,0x1C,0x78,0x2F, 0x25,0x68,0x96,0x2F,0x2F,0x2F,0x2F,0x2F,0x2F,0x2F,0x2F,0x70,0x68,0x98,0x76,0x53, 0x4E,0x4F,0x46,0x2B,0x21,0x41,0x68,0x11,0x24,0x04,0x4A, 0x41,0x7F,0x4A,0x46,0x7A,0x68,0xA9,0xC6,0x4A,0x41, 0x76,0x21,0x2B,0x1F,0xD1,0x44,0x12,0x52,0x2F,0x25])

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(('127.0.0.1', 5173))

payload = b''
while len(payload) < N:
    chunk = s.recv(N - len(payload))
    if not chunk:
        break
    payload += chunk

print(f'received {len(payload)} bytes')
shellcode = bytes(a ^ b for a, b in zip(byte_1EC120, payload))
print(shellcode)
open("shellcode.bin", "wb").write(shellcode)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```py
from capstone import *
from capstone.x86 import *

shell = open("shellcode.bin", "rb").read()

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True

insns = list(md.disasm(shell, 0x0))

def fmt_op(op):
    if op.type == X86_OP_REG:
        return insn.reg_name(op.reg)
    if op.type == X86_OP_IMM:
        return "0x{:x}".format(op.imm)
    if op.type == X86_OP_MEM:
        seg = ""
        base = ""
        idx = ""
        disp = ""
        if op.mem.base != 0:
            base = insn.reg_name(op.mem.base)
        if op.mem.index != 0:
            idx = insn.reg_name(op.mem.index)
        if op.mem.disp != 0:
            disp = "{:#x}".format(op.mem.disp)
        mem = ""
        if base:
            mem += base
        if idx:
            mem += "+" + idx
        if disp:
            mem += "+" + disp
        return "[" + mem + "]"
    return "?"

print(f"Shellcode length: {len(shell)} bytes\n")
for insn in insns:
    print("<REDACTED_FLAG>:\t{:<8}\t{}".format(insn.address, insn.mnemonic, insn.op_str))
```

## Source

- Repository: `infobahnctf/CTF-2025`
- Path: `beginner/blinkenlights/README.md`
- Commit: `4fd49c2a87ef83fbb19d5eb674b149c99a43122d`
- URL: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/beginner/blinkenlights/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
