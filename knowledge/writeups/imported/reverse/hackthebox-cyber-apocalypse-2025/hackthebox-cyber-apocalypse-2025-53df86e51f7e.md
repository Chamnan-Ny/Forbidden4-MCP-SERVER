# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-402C66C53CA02CDA`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: reversing/[Hard] Gateway/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Hard]%20Gateway/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Gateway 17th March 2025 Prepared By: FizzBuzz101 Challenge Author: FizzBuzz101 Difficulty: Hard

## Concept

The binary is statically linked and stripped. In this day and era, this really shouldn't be a problem thanks to IDA FLARE signatures or Binary Ninja sigkit. Additionally, library functions aren't heavily used in this challenge. One can find main as the last call in _start is effectively libc_start_main(main, .... This makes main at sub_8049b7c. Unfortunately, the decompilation looks really broken halfway through the function in Binary Ninja (and IDA as well).

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Intermediate Reverse Engineering Abilities
- x86 Architectural Knowledge on Segmentation Registers

## Phases

### analysis: Preliminary Analysis

The binary is statically linked and stripped. In this day and era, this really shouldn't be a problem thanks to IDA FLARE signatures or Binary Ninja sigkit. Additionally, library functions aren't heavily used in this challenge. One can find main as the last call in _start is effectively libc_start_main(main, .... This makes main at sub_8049b7c. Unfortunately, the decompilation looks really broken halfway through the function in Binary Ninja (and IDA as well).

Documented artifact:
08049b7c  int32_t sub_8049b7c()

08049b83      void* const __return_addr_1 = __return_addr
08049b86      int32_t ebp
08049b86      int32_t var_8 = ebp
08049b8c      void* var_18 = &arg_4
08049b9e      void* gsbase
08049b9e      int32_t eax = *(gsbase + 0x14)
08049ba4      int32_t var_24 = eax
08049ba7      bool p = unimplemented  {xor eax, eax}
08049ba7      bool a = undefined
08049ba9      int32_t var_a4 = 0
08049bc5      void s_2
08049bc5      __builtin_memset(s: &s_2, c: 0, n: 0x7c)
08049bd9      void s_1
08049bd9      __builtin_memset(s: &s_1, c: 0, n: 0x80)
08049bf0      void var_124
08049bf0      int32_t ecx
08049bf0      int32_t esi
08049bf0      int32_t edi
08049bf0      edi, esi, ecx = __builtin_memcpy(dest: &var_124, src: &data_80de860, n: 0x80)
08049bf2      int32_t s
08049bf2      __builtin_memset(&s, c: 0, n: 0x18)
08049c34      int32_t* var_1e4 = &s
08049c34      int32_t var_1e8 = ecx
08049c34      void* const var_1ec = &data_80de860
08049c34      int32_t* var_1f0 = &data_8114000
08049

### analysis: Obfuscation Analysis

It's time to go to the disassembly. Here, some values are moved into a context structure that is saved into ebx. Then, the program pushes all the general purpose registers and eflags register onto the stack. It also pushes 0x23, sub_8049c4b, 0x33, sub_80499b9 onto the stack. Note that sub_8049c4b expects the stack to return back to where eflags is on top, before restoring the eflags and general purpose registers. Then, a ret far instruction is used. According to x86 documentation, ret far pops t

Documented artifact:
08049bf2  c78544feffff0000…  mov     dword [ebp-0x1bc {s}], 0x0
08049bfc  c78548feffff0000…  mov     dword [ebp-0x1b8 {var_1c0}], 0x0
08049c06  c7854cfeffff0000…  mov     dword [ebp-0x1b4 {var_1bc}], 0x0
08049c10  c78550feffff0000…  mov     dword [ebp-0x1b0 {var_1b8}], 0x0
08049c1a  c78554feffff0000…  mov     dword [ebp-0x1ac {var_1b4}], 0x0
08049c24  c78558feffff0000…  mov     dword [ebp-0x1a8 {var_1b0}], 0x0
08049c2e  8d8544feffff       lea     eax, [ebp-0x1bc {s}]
08049c34  60                 pushad   {var_1e4} {s} {var_1e8} {var_1ec} {var_1f0} {var_1f4} {var_1f0} {var_1f8} {var_8} {var_1fc} {var_200}  {data_80de860}  {data_8114000}
08049c35  9c                 pushfd   {var_204}
08049c36  89c3               mov     ebx, eax {s}
08049c38  6a23               push    0x23 {var_208}
08049c3a  8d054b9c0408       lea     eax, [sub_8049c4b]
08049c40  50                 push    eax {var_20c}  {sub_8049c4b}
08049c41  6a33               push    0x33 {var_210}
08049c43

**Expected:** return back to where eflags is on top, before restoring the eflags and general purpose registers.

### analysis: Obfuscation Analysis (command 2)

It's time to go to the disassembly. Here, some values are moved into a context structure that is saved into ebx. Then, the program pushes all the general purpose registers and eflags register onto the stack. It also pushes 0x23, sub_8049c4b, 0x33, sub_80499b9 onto the stack. Note that sub_8049c4b expects the stack to return back to where eflags is on top, before restoring the eflags and general purpose registers. Then, a ret far instruction is used. According to x86 documentation, ret far pops t

Documented artifact:
080499b9  int32_t sub_80499b9()

080499fd      sub_80497b5()
08049a02      return &data_8114000

**Expected:** return back to where eflags is on top, before restoring the eflags and general purpose registers.

### analysis: Obfuscation Analysis (command 3)

It's time to go to the disassembly. Here, some values are moved into a context structure that is saved into ebx. Then, the program pushes all the general purpose registers and eflags register onto the stack. It also pushes 0x23, sub_8049c4b, 0x33, sub_80499b9 onto the stack. Note that sub_8049c4b expects the stack to return back to where eflags is on top, before restoring the eflags and general purpose registers. Then, a ret far instruction is used. According to x86 documentation, ret far pops t

Documented artifact:
080497b5  int32_t sub_80497b5()

080497c2      data_811531c = 0x1337
080497ce      return &data_8114000

**Expected:** return back to where eflags is on top, before restoring the eflags and general purpose registers.

### analysis: Cleaning up the Analysis

Now that we understand this Heavensgate sequence, let's perform some patching to help clean up this Heavensgate sequence. Scrolling through main, we know that this sequence is mostly inlined, but it only happens a few times. Recall that first the ret far happens to a 64-bit function stub, from which the real function gets called. We can just patch the binary such that the call happens in the stub leading up to the ret far, and nop other sequences out. I patched the above sequence to just a call

Documented artifact:
08049bf2  e846040000         call    seed_804a03d
08049bf7  90                 nop     
08049bf8  90                 nop     
08049bf9  90                 nop     
08049bfa  90                 nop     
08049bfb  90                 nop     
08049bfc  90                 nop     
08049bfd  90                 nop

**Expected:** mov edi, eax
call sub_804a118
...
08049e29  89c7               mov     edi, eax
08049e2b  be01000000         mov     esi, 0x1
08049e30  e81c030000         call    sub_804a151

### analysis: Cleaning up the Analysis (command 2)

Now that we understand this Heavensgate sequence, let's perform some patching to help clean up this Heavensgate sequence. Scrolling through main, we know that this sequence is mostly inlined, but it only happens a few times. Recall that first the ret far happens to a 64-bit function stub, from which the real function gets called. We can just patch the binary such that the call happens in the stub leading up to the ret far, and nop other sequences out. I patched the above sequence to just a call

Documented artifact:
mov edi, 0
lea esi, [ebp - 0x9c]
mov edx, 0x80
call    sub_8049fd3

**Expected:** mov edi, eax
call sub_804a118
...
08049e29  89c7               mov     edi, eax
08049e2b  be01000000         mov     esi, 0x1
08049e30  e81c030000         call    sub_804a151

### analysis: Cleaning up the Analysis (command 3)

Now that we understand this Heavensgate sequence, let's perform some patching to help clean up this Heavensgate sequence. Scrolling through main, we know that this sequence is mostly inlined, but it only happens a few times. Recall that first the ret far happens to a 64-bit function stub, from which the real function gets called. We can just patch the binary such that the call happens in the stub leading up to the ret far, and nop other sequences out. I patched the above sequence to just a call

Documented artifact:
080497fc  uint32_t sub_80497fc(char arg1)

08049815      uint8_t var_8_2 = not.b(arg1) ^ 0x5a
08049829      uint8_t eax_4 = var_8_2 > 4
0804983e      uint8_t eax_8 = eax_4 u>> 5 | eax_4 > 1).b & 0x55))

**Expected:** mov edi, eax
call sub_804a118
...
08049e29  89c7               mov     edi, eax
08049e2b  be01000000         mov     esi, 0x1
08049e30  e81c030000         call    sub_804a151

### analysis: Analyzing the De-obfuscated Binary

Here is main with some variables cleaned up. Some of it is still a bit broken due to register calling convention and the polyglot nature of the binary, but the overall flow is there. The input is read, ensured to be 33 bytes long (with the last byte nulled out). The byte transformation function is applied, which swaps the position of the even and the odd bits, the input is shuffled with the prng, and then crc64 is computed on each byte before being compared to an answer.

Documented artifact:
08049b7c  int80_t main_8049b7c()

08049b83      void* const __return_addr_1 = __return_addr
08049b8c      void* var_18 = &arg_4
08049b9e      void* gsbase
08049b9e      int32_t eax = *(gsbase + 0x14)
08049ba9      char buffer[0x80]
08049ba9      buffer[0].d = 0
08049bc5      __builtin_memset(s: &buffer[4], c: 0, n: 0x7c)
08049bd9      uint32_t computed[0x20]
08049bd9      __builtin_memset(s: &computed, c: 0, n: 0x80)
08049bf0      uint32_t var_124[0x20]
08049bf0      __builtin_memcpy(dest: &var_124, src: &data_80de860, n: 0x80)
08049bf2      seed_804a03d()
08049c5b      print_805abe0(data_8114450, 0)
08049c6d      print_8058b00(data_8114068)
08049c7f      print_8058b00(&data_80de6a4)
08049c91      print_8058b00(&data_80de6f0)
08049ca3      print_8058b00("And fall down into the mortal re…")
08049cb5      int80_t result = sub_8052700(&data_80de768)
08049cdd      int32_t eax_3 = read_8049fd3(fd: 0, &buffer, n: 0x80)
08049d2d      char var_1d5_1
08049d2d      
08049d2d      if (eax_3 == 0x21

### flag_recovery: Deriving the flag

First, we write some helper functions to reverse these operations: The purpose of gen_shuffle is for us to find the shuffle order and reverse it. I chained these helpers together to find the flag:

```c
static uint64_t xstate1;
static uint64_t xstate2;
static uint8_t rounds;

void seed() {
    xstate1 = 0xcafebabedeadbeefULL;
    xstate2 = 0xfeedfacecafebabeULL;
    rounds = 1;
}

uint64_t xorshift128p() {
    uint64_t answer = 0;
    uint64_t t = 0;
    
    for (int i = 0; i > 17);
        t ^= s ^ (s >> 26);
        
        xstate2 = t;
        answer = t + s;
    }
    
    rounds = t & 0xFF;
    return answer;
}

uint8_t char_bit_twiddle(uint8_t c) {
    uint64_t temp = 0;
    temp = ((uint64_t)c & 0b01010101) > 1;
    return (uint8_t)temp;
}

uint64_t crc64(uint8_t *s, size_t n) {
    uint64_t crc=0xFFFFFFFFFFFFFFFFULL;
    
    for(size_t i=0;i> 1) ^ 0xC96C5795D7870F42;
            } else {
                crc >>= 1;
            }
        }
    }
    return ~crc;
}

int *gen_shuffle(char *inp, size_t len) {
    int *idx = malloc(sizeof(int)*len);
    for (int i = 0; i < len; i++) {
        idx[i] = i; 
    }
    for (size_t i = 0; i < len; i++) {
        uint64_t replace = xorshift128p() % len;
        int temp = idx[replace];
        idx[replace] = idx[i];
        idx[i] = temp; 
    }
    return idx;
}
```

### flag_recovery: Deriving the flag (command 2)

First, we write some helper functions to reverse these operations: The purpose of gen_shuffle is for us to find the shuffle order and reverse it. I chained these helpers together to find the flag:

```c
void main() {
    uint32_t ans[0x20] = {0xb62a1500, 0x1d5c0861, 0x4c6f6e28, 0x4312c5af, 0x3cd56ab6, 0x1e6ab55b, 0x3cd56ab6, 0xc06c89bf, 0xed3f1f80, 0xbaf0e1e8, 0xbfab26a6, 0x3cd56ab6, 0xb3e0301b, 0xbaf0e1e8, 0xe1e5eb68, 0xb0476f74, 0xb3e0301b, 0x3cd56ab6, 0xbfab26a6, 0xe864d8ce, 0x4c6f6e28, 0x4312c5af, 0xb3e0301b, 0x9d14f94b, 0xee9840ef, 0x3cd56ab6, 0xbfab26a6, 0xbfab26a6, 0x9d14f94b, 0xbaf0e1e8, 0x14dd3bc7, 0x97329582};
    uint8_t inp[0x21] = {0};
    seed();
    int *shuffle_idx = gen_shuffle(inp, 0x20);
    for (int i = 0; i < 0x20; i++) {
        uint8_t b = 0;
        for (uint16_t c = 0; c <= 255; c++) {
            b = (uint8_t)c;
            uint32_t val = crc64(&b, 1);
            if (val == ans[i])
                break;
        }
        inp[shuffle_idx[i]] = char_bit_twiddle(b);
    }
    free(shuffle_idx);
    for (int i = 0; i < 0x20; i++) {
        printf("%c", inp[i]);
    }

    puts("");
}
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `reversing/[Hard] Gateway/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Hard]%20Gateway/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
