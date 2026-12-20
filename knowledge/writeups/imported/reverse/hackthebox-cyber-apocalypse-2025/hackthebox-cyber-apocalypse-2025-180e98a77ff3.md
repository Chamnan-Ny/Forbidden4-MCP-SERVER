# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26269FB2B8D9DB61`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: reversing/[Medium] Singlestep/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Medium]%20Singlestep/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Singlestep 17th March 2025 Prepared By: FizzBuzz101 Challenge Author: FizzBuzz101 Difficulty: Medium

## Concept

Starting from main in Binja, we see a function call to sub_43e0. However, that function doesn't even make sense! In IDA, these aren't even recognized as functions. What could be going on? Afterall, the program is printing out messages and also asking for our input. Running the program under strace reveals a mprotect call that marked a section as RWX. Additionally, Binja recognizes an _INIT_1 function, which comes from the .init_array section at sub_13c0. Looking more into strace, we can pretty much deduce what this function is doing. The initializer function opens the binary itself to parse for some ELF headers. The strings in decompilation reveal that it is looking for the .text section. It

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Intermediate Reverse Engineering Abilities
- Binary Scripting Capabilities
- Rudimentary Linear Algebra Knowledge

## Tools

pwntools, gdb, strings, file, strace

## Phases

### analysis: Preliminary Analysis

Starting from main in Binja, we see a function call to sub_43e0. However, that function doesn't even make sense! In IDA, these aren't even recognized as functions. What could be going on? Afterall, the program is printing out messages and also asking for our input. Running the program under strace reveals a mprotect call that marked a section as RWX. Additionally, Binja recognizes an _INIT_1 function, which comes from the .init_array section at sub_13c0. Looking more into strace, we can pretty m

Documented artifact:
00008fe0  int32_t main(int32_t argc, char** argv, char** envp)

00008fe0  f30f1efa           endbr64 
00008fe4  55                 push    rbp {__saved_rbp}
00008fe5  4889e5             mov     rbp, rsp {__saved_rbp}
00008fe8  488b0529600100     mov     rax, qword [rel stdout]
00008fef  be00000000         mov     esi, 0x0
00008ff4  4889c7             mov     rdi, rax
00008ff7  e89481ffff         call    setbuf
00008ffc  b800000000         mov     eax, 0x0
00009001  e8dab3ffff         call    sub_43e0
00009006  b800000000         mov     eax, 0x0
0000900b  5d                 pop     rbp {__saved_rbp}
0000900c  c3                 retn     {__return_addr}

**Expected:** we see a function call to sub_43e0.

### analysis: Preliminary Analysis (command 2)

Starting from main in Binja, we see a function call to sub_43e0. However, that function doesn't even make sense! In IDA, these aren't even recognized as functions. What could be going on? Afterall, the program is printing out messages and also asking for our input. Running the program under strace reveals a mprotect call that marked a section as RWX. Additionally, Binja recognizes an _INIT_1 function, which comes from the .init_array section at sub_13c0. Looking more into strace, we can pretty m

Documented artifact:
000043e0  int64_t sub_43e0(int16_t arg1 @ rax, int16_t arg2 @ rbx)

000043e0  9c                 pushfq   {var_8}
000043e1  813501000000e1e8…  xor     dword [rel data_43ec], 0xaeee8e1  {0xfa1e0ff3}
000043eb  9d                 popfq    {var_8}
000043ec  12e7               adc     ah, bh
000043ee  f0                 ??

000043ef                                               f0                 .       .

**Expected:** we see a function call to sub_43e0.

### analysis: Preliminary Analysis (command 3)

Starting from main in Binja, we see a function call to sub_43e0. However, that function doesn't even make sense! In IDA, these aren't even recognized as functions. What could be going on? Afterall, the program is printing out messages and also asking for our input. Running the program under strace reveals a mprotect call that marked a section as RWX. Additionally, Binja recognizes an _INIT_1 function, which comes from the .init_array section at sub_13c0. Looking more into strace, we can pretty m

Documented artifact:
openat(AT_FDCWD, "/proc/self/exe", O_RDONLY) = 3
read(3, "\177ELF\2\1\1\0\0\0\0\0\0\0\0\0\3\0>\0\1\0\0\0`\22\0\0\0\0\0\0"..., 64) = 64
lseek(3, 123216, SEEK_SET)              = 123216
lseek(3, 125008, SEEK_SET)              = 125008
read(3, "\1\0\0\0\3\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0C\340\1\0\0\0\0\0"..., 64) = 64
getrandom("\x40\x11\xbb\x3c\x05\x5d\x45\x44", 8, GRND_NONBLOCK) = 8
brk(NULL)                               = 0x5f497b759000
brk(0x5f497b77a000)                     = 0x5f497b77a000
lseek(3, 122947, SEEK_SET)              = 122947
read(3, "\0.shstrtab\0.interp\0.note.gnu.pro"..., 266) = 266
lseek(3, 123216, SEEK_SET)              = 123216
read(3, "\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0"..., 64) = 64
lseek(3, 123280, SEEK_SET)              = 123280
read(3, "\v\0\0\0\1\0\0\0\2\0\0\0\0\0\0\0\30\3\0\0\0\0\0\0\30\3\0\0\0\0\0\0"..., 64) = 64
lseek(3, 123344, SEEK_SET)              = 123344
read(3, "\23\0\0\0\7\0\0\0\2\0\0\0\0\0

**Expected:** we see a function call to sub_43e0.

### analysis: Metamorphic Code Analysis

Hopefully, this binary doesn't really implement anti-debug (strace doesn't show any ptrace calls). Let's run this in gef to analyze how this binary self-decrypts. Let's break at (0x0000555555554000 + 0x43e0), which is the first instance of the obfuscation mechanism from main. By the time we hit the last popf in that initial sequence, we see the code in the following state: An endbr64 instruction appears, which is commonly the first instruction in function prologues since the introduction of Inte

Documented artifact:
0x5555555583e0:  pushf  
   0x5555555583e1:  xor    DWORD PTR [rip+0x1],0xaeee8e1        # 0x5555555583ec
=> 0x5555555583eb:  popf   
   0x5555555583ec:  endbr64 
   0x5555555583f0:  pushf  
   0x5555555583f1:  xor    DWORD PTR [rip+0xfffffffffffffff1],0xaeee8e1        # 0x5555555583ec
   0x5555555583fb:  popf

**Expected:** show any ptrace calls).

### analysis: Metamorphic Code Analysis (command 2)

Hopefully, this binary doesn't really implement anti-debug (strace doesn't show any ptrace calls). Let's run this in gef to analyze how this binary self-decrypts. Let's break at (0x0000555555554000 + 0x43e0), which is the first instance of the obfuscation mechanism from main. By the time we hit the last popf in that initial sequence, we see the code in the following state: An endbr64 instruction appears, which is commonly the first instruction in function prologues since the introduction of Inte

Documented artifact:
0x5555555583fc:  pushf  
   0x5555555583fd:  xor    BYTE PTR [rip+0x1],0x6e        # 0x555555558405
=> 0x555555558404:  popf   
   0x555555558405:  push   rbp
   0x555555558406:  pushf  
   0x555555558407:  xor    BYTE PTR [rip+0xfffffffffffffff7],0x6e        # 0x555555558405
   0x55555555840e:  popf

**Expected:** show any ptrace calls).

### analysis: Metamorphic Code Analysis (command 3)

Hopefully, this binary doesn't really implement anti-debug (strace doesn't show any ptrace calls). Let's run this in gef to analyze how this binary self-decrypts. Let's break at (0x0000555555554000 + 0x43e0), which is the first instance of the obfuscation mechanism from main. By the time we hit the last popf in that initial sequence, we see the code in the following state: An endbr64 instruction appears, which is commonly the first instruction in function prologues since the introduction of Inte

Documented artifact:
0x55555555840f:  pushf  
   0x555555558410:  xor    WORD PTR [rip+0x8],0xbd49        # 0x555555558421
   0x555555558419:  xor    BYTE PTR [rip+0x3],0xf8        # 0x555555558423
=> 0x555555558420:  popf   
   0x555555558421:  mov    rbp,rsp
   0x555555558424:  pushf  
   0x555555558425:  xor    WORD PTR [rip+0xfffffffffffffff3],0xbd49        # 0x555555558421
   0x55555555842e:  xor    BYTE PTR [rip+0xffffffffffffffee],0xf8        # 0x555555558423
   0x555555558435:  popf

**Expected:** show any ptrace calls).

### analysis: Deobfuscating

Obviously, figuring out what the program is doing via single-stepping in gdb is not fun. One can try it, but soon will realize that the program is quite long (from a single stepping perspective). Let's write a deobfuscator! There are many ways to approach this. I used capstone for instruction disassembly and pwntools for ELF section parsing. Starting from the main function, I applied a depth first search traversal approach for automatic binary deobfuscation. For each xor decryption sequence (pus

```py
from pwn import *
import capstone
import sys
import ctypes

def xor(a, b):
    return bytes([a ^ b for a, b in zip(a, b)])

def disas_single(data):
    disas = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    inst = next(disas.disasm(data, 0))
    return inst, inst.size, inst.mnemonic

def deobufscate(elf, code, text_off, text_end, addr, modified):
    stop = False
    while not stop:
        inst, sz, mneumonic = disas_single(code[addr:])
        if mneumonic == 'ret':
            stop = True
        elif mneumonic == 'call':
            call_dst = addr + ctypes.c_int64(int(inst.op_str, 16)).value
            if call_dst >= text_off and call_dst <= text_end:
                deobufscate(elf, code, text_off, text_end, call_dst, modified)
        elif mneumonic == 'xor':
            if '[rip + ' in inst.op_str:
                rip_rel = int(inst.op_str.split('[rip + ')[1].split(']')[0], 16)
                key = int(inst.op_str.split(',')[1], 16)
                decrypt = b''
                if inst.op_str.startswith('qword ptr '):
                    decrypt = xor(p64(key), code[addr + sz + rip_rel: addr + sz + rip_rel + 8])
                elif inst.op_str.startswith('dword ptr '):
                    decrypt = xor(p32(key), code[addr + sz + rip_rel: addr + sz + rip_rel + 4])
                elif inst.op_str.startswith('word ptr '):
                    decrypt = xor(p16(key), code[addr + sz + rip_rel: addr + sz + rip_rel + 2])
                elif inst.op_str.startswith('byte ptr '):
                    decrypt = xor(p8(key), code[addr + sz + rip_rel: addr + sz + rip_rel + 1])
                assert(len(decrypt) in [1, 2, 4, 8])
                for i, b in enumerate(decrypt):
                    modified[addr + sz + rip_rel + i] = b
                for i in range(addr, addr + sz):
                    modified[i] = 0x90
                if code[addr - 0x1] == 0x9c:
                    modified[addr - 0x1] = 0x90
                if code[addr + sz] == 0x9d:
                    modified[addr + sz] = 0x90
            elif '[rip -' in inst.op_str:
                for i in range(addr, addr + sz):
                    modified[i] = 0x90
                if code[addr - 0x1] == 0x9c:
                    modified[addr - 0x1] = 0x90
                if code[addr + sz] == 0x9d:
                    modified[addr + sz] = 0x90
            code = bytes(modified)
        addr += sz

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print(f'{sys.argv[0]} obfuscated main_offset')
        exit(1)
    elf = ELF(sys.argv[1])
    main = int(sys.argv[2], 16)
    text_off = elf.get_section_by_name('.text').header.sh_offset
    text_end = elf.get_section_by_name('.text').header.sh_offset + elf.get_section_by_name('.text').header.sh_size
    sz = text_off + text_end
    with open(elf.path, 'rb') as f:
        full = f.read()
    data = full[:sz]
    modified = bytearray(data)
    deobufscate(elf, data, text_off, text_end, main, modified)
    with open(f'{elf.path}_deobfuscate', 'wb') as f:
        f.write(bytes(modified) + full[sz:])
```

**Expected:** return a behaviorally equivalent binary but with the obfuscation removed.

### analysis: Reversing the de-obfuscated version

Here is sub_4500 again: sub_1820 is this: sub_2180 is this: sub_1ca0 is this: These are initializer, setters, and getters for a 2d array of int64_t, like matrices. The struct is this: sub_3690 is just strlen: sub_3ea0 is a lose function, while sub_3fc0 is a win function based on the strings. sub_2630 is harder to discern, however it is taking in 3 matrices based on how those variables are used in the matrix initialization function. Upon retyping and looking at the algorithm, we see that it is ju

Documented artifact:
000043e0  int64_t sub_43e0()

00004492      void* fsbase
00004492      int64_t rax = *(fsbase + 0x28)
00004512      int64_t var_218
00004512      __builtin_memset(s: &var_218, c: 0, n: 0x200)
00005991      void var_278
00005991      sub_1820(&var_278, 4, 4)
00005a78      void var_258
00005a78      sub_1820(&var_258, 4, 4)
00005b5f      void var_238
00005b5f      sub_1820(&var_238, 4, 4)
00005c71      sub_2180(&var_278, 0, 0, 0x58)
00005d97      sub_2180(&var_278, 0, 1, -0x11)
00005ea9      sub_2180(&var_278, 0, 2, 0x13)
00005fcf      sub_2180(&var_278, 0, 3, -0x39)
000060e1      sub_2180(&var_278, 1, 0, 0x2d)
00006207      sub_2180(&var_278, 1, 1, -9)
00006319      sub_2180(&var_278, 1, 2, 0xa)
0000643f      sub_2180(&var_278, 1, 3, -0x1d)
00006565      sub_2180(&var_278, 2, 0, -0x38)
00006677      sub_2180(&var_278, 2, 1, 0xb)
0000679d      sub_2180(&var_278, 2, 2, -0xc)
000068af      sub_2180(&var_278, 2, 3, 0x24)
000069d5      sub_2180(&var_278, 3, 0, -0x28)
0

**Expected:** we see that it is just matrix multiplication.

### analysis: Reversing the de-obfuscated version (command 2)

Here is sub_4500 again: sub_1820 is this: sub_2180 is this: sub_1ca0 is this: These are initializer, setters, and getters for a 2d array of int64_t, like matrices. The struct is this: sub_3690 is just strlen: sub_3ea0 is a lose function, while sub_3fc0 is a win function based on the strings. sub_2630 is harder to discern, however it is taking in 3 matrices based on how those variables are used in the matrix initialization function. Upon retyping and looking at the algorithm, we see that it is ju

Documented artifact:
00001820  int64_t* sub_1820(int64_t* arg1, int64_t arg2, int64_t arg3)

00001930      *arg1 = arg2
00001989      arg1[1] = arg3
00001aac      arg1[2] = calloc(n: arg2 * arg3, elem_size: 8)
00001ae2      return arg1

**Expected:** we see that it is just matrix multiplication.

### analysis: Reversing the de-obfuscated version (command 3)

Here is sub_4500 again: sub_1820 is this: sub_2180 is this: sub_1ca0 is this: These are initializer, setters, and getters for a 2d array of int64_t, like matrices. The struct is this: sub_3690 is just strlen: sub_3ea0 is a lose function, while sub_3fc0 is a win function based on the strings. sub_2630 is harder to discern, however it is taking in 3 matrices based on how those variables are used in the matrix initialization function. Upon retyping and looking at the algorithm, we see that it is ju

Documented artifact:
00002180  int64_t sub_2180(int64_t* arg1, int64_t arg2, int64_t arg3, int64_t arg4)

000022d6      if (arg2 u>= *arg1)
00002300          return 0
00002300      
000023ac      if (arg3 u>= arg1[1])
000023d6          return 0
000023d6      
000025c7      *(arg1[2] + ((arg3 + arg1[1] * arg2) << 3)) = arg4
000025ef      return 1

**Expected:** we see that it is just matrix multiplication.

### analysis: Finding the correct input

Retrieving the correct input from this crackme is quite simple. We first find the inverse of the program's matrix: Then we apply the simple transformations on the input: We get BFCF-EJJL-CKKL-BLJQ. Typing this into the program should result in the proper flag (which is XOR stream encrypted by the correct serial).

```py
import numpy as np

matrix = np.array([[88, -17, 19, -57], [45, -9, 10, -29], [-56, 11, -12, 36], [-40, 8, -9, 26]])

ans = np.linalg.inv(matrix)
```

### analysis: Finding the correct input (command 2)

Retrieving the correct input from this crackme is quite simple. We first find the inverse of the program's matrix: Then we apply the simple transformations on the input: We get BFCF-EJJL-CKKL-BLJQ. Typing this into the program should result in the proper flag (which is XOR stream encrypted by the correct serial).

```py
flag = ''
for i in range(4):
    for j in range(4):
        flag += chr(round(ans[i][j]) + i * j + 0x41)
    flag += '-'
flag = flag[:-1]
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `reversing/[Medium] Singlestep/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Medium]%20Singlestep/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
