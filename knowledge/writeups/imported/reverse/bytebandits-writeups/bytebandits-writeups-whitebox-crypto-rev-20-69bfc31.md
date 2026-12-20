# whitebox crypto (rev 20)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79E8184772A55183`
> Repository: ByteBandits/writeups
> Original path: tum-ctf-teaser-2015/rev/whitebox crypto/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/tum-ctf-teaser-2015/rev/whitebox%20crypto/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Tum CTF Teaser 2015
**Difficulty:** 

## Description

Public tum ctf teaser 2015 write-up for whitebox crypto (rev 20).

## Concept

Reproduce the documented solution for whitebox crypto (rev 20) and recover the flag.

## Objective

Reproduce the documented solution for whitebox crypto (rev 20) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/4 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools, gdb, objdump, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Do not panic, it's only XTEA! I wonder what the key was...

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
void encipher(unsigned int num_rounds, uint32_t v[2], uint32_t const key[4]) {
    unsigned int i;
    uint32_t v0=v[0], v1=v[1], sum=0, delta=0x9E3779B9;
    for (i=0; i > 5)) + v1) ^ (sum + key[sum & 3]);
        sum += delta;
        v1 += (((v0 > 5)) + v0) ^ (sum + key[(sum>>11) & 3]);
    }
    v[0]=v0; v[1]=v1;
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
file ./xtea
./xtea: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.6.32, BuildID[sha1]=331f96cc8eefbf07d5752cf9e8cf4facb32ba8ff, not stripped
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
./xtea AAAAAAAAAAAAAAAA
4a584fe6 116e650b
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
gdb-peda$ pdisass encipher
Dump of assembler code for function encipher:
   0x00000000004005a0 :		mov    ecx,DWORD PTR [rdi+0x4]
   0x00000000004005a3 :		push   r12
   0x00000000004005a5 :		push   rbp
   0x00000000004005a6 :		push   rbx
   0x00000000004005a7 :		mov    edx,ecx
   0x00000000004005a9 :		mov    eax,ecx
   0x00000000004005ab :	shr    edx,0x5
   0x00000000004005ae :	shl    eax,0x4
   0x00000000004005b1 :	xor    eax,edx
   0x00000000004005b3 :	add    eax,ecx
   0x00000000004005b5 :	xor    eax,0x7b707868
   0x00000000004005ba :	add    eax,DWORD PTR [rdi]
   0x00000000004005bc :	mov    r10d,eax
   0x00000000004005bf :	mov    edx,eax
   0x00000000004005c1 :	shl    eax,0x4
   0x00000000004005c4 :	shr    r10d,0x5
   0x00000000004005c8 :	xor    r10d,eax
   0x00000000004005cb :	add    r10d,edx
   0x00000000004005ce :	xor    r10d,0x1b58ea2e
   0x00000000004005d5 :	lea    r11d,[r10+rcx*1]
   0x00000000004005d9 :	mov    r9d,r11d
   0x00000000004005dc :	mov    eax,r11d
   0x00000000004005df :	shl    eax,0x4
   0x00000000004005e2 :	shr    r9d,0x5
   0x00000000004005e6 :	xor    r9d,eax
   0x00000000004005e9 :	add    r9d,r11d
   0x00000000004005ec :	xor    r9d,0xba9ae30
   0x00000000004005f3 :	lea    eax,[r9+rdx*1]
   0x00000000004005f7 :	mov    r12d,eax
   0x00000000004005fa :	mov    edx,eax
   0x00000000004005fc :	shl    edx,0x4
   0x00000000004005ff :	shr    r12d,0x5
   0x0000000000400603 :	xor    r12d,edx
   0x0000000000400606 :	add    r12d,eax
   0x0000000000400609 :	xor    r12d,0x9bd661db
   0x0000000000400610 :	lea    r10d,[r12+r11*1]
   0x0000000000400614 :	mov    r8d,r10d
   0x0000000000400617 :	mov    edx,r10d
   0x000000000040061a :	shl    edx,0x4
   0x000000000040061d :	shr    r8d,0x5
   0x0000000000400621 :	xor    r8d,edx
   0x0000000000400624 :	add    r8d,r10d
   0x0000000000400627 :	xor    r8d,0x9bd661db
   0x000000000040062e :	lea    r9d,[r8+rax*1]
   0x0000000000400632 :	mov    ebp,r9d
   0x0000000000400635 :	mov    eax,r9d
   0x0000000000400638 :	shl    eax,0x4
   0x000000000040063b :	shr    ebp,0x5
   0x000000000040063e :	xor    ebp,eax
   0x0000000000400640 :	add    ebp,r9d
   0x0000000000400643 :	xor    ebp,0x4818a1a2
   0x0000000000400649 :	lea    r12d,[rbp+r10*1+0x0]
   .
   .
   .
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
>>> from pwn import *
>>> p32(0x7b707868)
'<REDACTED_FLAG>'
>>> p32((0xba9ae30-delta)&0xffffffff)
'w4rm'
>>> p32((0x9bd661db-delta*2)&0xffffffff)
'ing_'
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `tum-ctf-teaser-2015/rev/whitebox crypto/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/tum-ctf-teaser-2015/rev/whitebox%20crypto/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
