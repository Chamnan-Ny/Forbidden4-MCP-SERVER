# eldercmp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E51922050DB9984`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-11-12-SECCONQuals/eldercmp/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/eldercmp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2022 11 12 SECCONQuals
**Difficulty:** 

## Description

The difference between this challenge and babycmp in theory is only a single byte, but it's actually a flag that completely changes what the binary does. There is a function called _detect_debugger in the init method table, which is called before the main function begins execution. This function looks as follows (decompilation using IDA Pro): It sets a signal handler, followed by arch_prctl(0x1012, 0) and arch_prctl(0x1001, heart). IDA unfortunately incorrectly specifies the type of the first parameter, so the numbers were taken out of assembly. The relevant PRCTL numbers can be found in the arch/x86/include/uapi/asm/prctl.h file in the kernel and the meaning of these can be found in arch_pr

## Concept

It is clear that rdi holds some sort of structure that holds all the relevant data for this code. We know it's size is 0x1A0 from the trampoline function. I created a structure and started filling out fields. First of all, at the end of this function we an spot two calls to puts. We can notice that the call at 1e83 does (rdi + 0x21) ^ 0x101010101010101, and as the value for rdi + 0x21 is initialized above, we can decode this to be the Correct! text. The puts at 1e41 prints the Wrong (based on rdi + 0x18). This leaves us with a constant table (with a weird zero gap) starting at 0x2a. The loop at 176a looks very much like key expansion, since the only data we control in this structure from the

## Objective

Reproduce the documented solution for eldercmp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial decompilation
- Initial decompilation (command 2)
- Patching the obfuscation out
- Code analysis

## Tools

gdb, file, ida

## Phases

### analysis: Initial decompilation

The difference between this challenge and babycmp in theory is only a single byte, but it's actually a flag that completely changes what the binary does. There is a function called _detect_debugger in the init method table, which is called before the main function begins execution. This function looks as follows (decompilation using IDA Pro): It sets a signal handler, followed by arch_prctl(0x1012, 0) and arch_prctl(0x1001, heart). IDA unfortunately incorrectly specifies the type of the first pa

Documented artifact:
unsigned __int64 _detect_debugger()
{
  signed __int64 v1; // rax
  signed __int64 v2; // rax
  struct sigaction v3; // [rsp+0h] [rbp-A8h] BYREF
  unsigned __int64 v4; // [rsp+98h] [rbp-10h]

  v4 = __readfsqword(0x28u);
  if ( !baby_mode )
  {
    v3.sa_flags = 4;
    sigemptyset(&v3.sa_mask);
    v3.sa_handler = (__sighandler_t)trampoline;
    sigaction(11, &v3, 0LL);
    v1 = sys_arch_prctl((struct task_struct *)(unsigned int)&loc_1012, 0, (unsigned __int64 *)&loc_1012);
    v2 = sys_arch_prctl(
           (struct task_struct *)((unsigned int)init_proc + 1),
           (int)heart,
           (unsigned __int64 *)((char *)init_proc + 1));
  }
  return v4 - __readfsqword(0x28u);
}

### analysis: Initial decompilation (command 2)

The difference between this challenge and babycmp in theory is only a single byte, but it's actually a flag that completely changes what the binary does. There is a function called _detect_debugger in the init method table, which is called before the main function begins execution. This function looks as follows (decompilation using IDA Pro): It sets a signal handler, followed by arch_prctl(0x1012, 0) and arch_prctl(0x1001, heart). IDA unfortunately incorrectly specifies the type of the first pa

Documented artifact:
char *__fastcall trampoline(__int64 a1, __int64 a2, ucontext_t *a3)
{
  unsigned __int64 *v4; // rdx
  char *result; // rax
  signed __int64 v6; // rax
  __int64 v7; // rdx
  _QWORD *v8; // rax
  const char *v9; // r14
  _QWORD *v10; // r13
  size_t v11; // rbp
  size_t v12; // r12
  char *v13; // rax

  v4 = (unsigned __int64 *)a3->uc_mcontext.gregs[16];// RIP
  result = (char *)*(unsigned __int8 *)v4;
  if ( (_BYTE)result == 0xF4 )                  // Instruction: F4 hlt
  {
    a3->uc_mcontext.gregs[16] = (greg_t)v4 + 1;
    return result;
  }
  if ( (_BYTE)result != 0xF )
    goto LABEL_11;
  a3->uc_mcontext.gregs[15] &= 0xFFFFFFFFFFFFFFF0LL;// RSP
  v6 = sys_arch_prctl((struct task_struct *)&loc_1004, (int)a3 + 168, v4);// ARCH_GET_GS
  result = (char *)*(unsigned __int8 *)(v7 + 1);
  if ( (_BYTE)result != 0xA2 )
  {
    if ( (_BYTE)result == 6 )                   // Instruction: 0F 06 clts
      return result;
LABEL_11:
    exit(1);
  }
  v8 = malloc(0x1A0u

### analysis: Patching the obfuscation out

I switched to Binary Ninja at this point, as I prefer it to IDA for this sort of challenges and started patching. The heart function's disassembly looks as follows: It seems that the code at 0x17c7 is shared and used to do these jumps. It seems to be roughly equivalent to the following assembly (although it obviously has more side effects): This means we can replace the code at 000014d2 with a direct jump to the target code (jmp 0x1808) and the function that Binary Ninja originally defined at th

Documented artifact:
000014a0  f30f1efa           endbr64 
000014a4  4157               push    r15 {var_8}
000014a6  4156               push    r14 {var_10}
000014a8  4155               push    r13 {var_18}
000014aa  4154               push    r12 {var_20}
000014ac  55                 push    rbp {var_28}
000014ad  4889fd             mov     rbp, rdi
000014b0  53                 push    rbx {var_30}
000014b1  4881ec98000000     sub     rsp, 0x98
000014b8  64488b0425280000â€¦  mov     rax, qword [fs:0x28]
000014c1  4889842488000000   mov     qword [rsp+0x88 {var_40}], rax
000014c9  31c0               xor     eax, eax  {0x0}
000014cb  488d1536030000     lea     rdx, [rel sub_1808]
000014d2  e9f0020000         jmp     sub_17c7

**Expected:** mov  rdi, rbp
and  rsp, 0xFFFFFFFFFFFFFFF0
jmp  rdx

### analysis: Code analysis

It is clear that rdi holds some sort of structure that holds all the relevant data for this code. We know it's size is 0x1A0 from the trampoline function. I created a structure and started filling out fields. First of all, at the end of this function we an spot two calls to puts. We can notice that the call at 1e83 does (rdi + 0x21) ^ 0x101010101010101, and as the value for rdi + 0x21 is initialized above, we can decode this to be the Correct! text. The puts at 1e41 prints the Wrong (based on rd

Documented artifact:
struct MainS __packed
{
    int64_t flag;
    int64_t flagLen;
    int64_t flagOff;
    int64_t wrongText;
    char wrongTextNull;
    int64_t correctText;
    char correctTextNull;
    uint8_t key[0x54];
    uint8_t keyExpanded[0x120];
};

### analysis: Code analysis (command 2)

It is clear that rdi holds some sort of structure that holds all the relevant data for this code. We know it's size is 0x1A0 from the trampoline function. I created a structure and started filling out fields. First of all, at the end of this function we an spot two calls to puts. We can notice that the call at 1e83 does (rdi + 0x21) ^ 0x101010101010101, and as the value for rdi + 0x21 is initialized above, we can decode this to be the Correct! text. The puts at 1e41 prints the Wrong (based on rd

Documented artifact:
000014a0  int64_t heart(struct MainS* arg1)

000014a4      int64_t r15
000014a4      int64_t var_8 = r15
000014a6      int64_t r14
000014a6      int64_t var_10 = r14
000014a8      int64_t r13
000014a8      int64_t var_18 = r13
000014aa      int64_t r12
000014aa      int64_t var_20 = r12
000014ac      int64_t rbp
000014ac      int64_t var_28 = rbp
000014b0      int64_t rbx
000014b0      int64_t var_30 = rbx
000014c1      void* fsbase
000014c1      int64_t var_40 = *(fsbase + 0x28)
0000180c      int32_t zmm0[0x4] = data_3100.o
00001814      arg1->wrongTextNull = 0
00001829      arg1->wrongText = 0x2f2f2f666f6e7356
00001837      arg1->key[0x10] = zmm0[0].b
00001837      arg1->key[0x11] = zmm0[0]:1.b
00001837      arg1->key[0x12] = zmm0[0]:2.b
00001837      arg1->key[0x13] = zmm0[0]:3.b
00001837      arg1->key[0x14] = zmm0[1].b
00001837      arg1->key[0x15] = zmm0[1]:1.b
00001837      arg1->key[0x16] = zmm0[1]:2.b
00001837      arg1->key[0x17] = zmm0[1]:3.b
00001837

### analysis: Code analysis (command 3)

It is clear that rdi holds some sort of structure that holds all the relevant data for this code. We know it's size is 0x1A0 from the trampoline function. I created a structure and started filling out fields. First of all, at the end of this function we an spot two calls to puts. We can notice that the call at 1e83 does (rdi + 0x21) ^ 0x101010101010101, and as the value for rdi + 0x21 is initialized above, we can decode this to be the Correct! text. The puts at 1e41 prints the Wrong (based on rd

```cpp
void encBlock(const uint8_t* input, uint8_t* output) {
    uint8_t f[16];
    uint8_t f2[16];
    for (int i = 0; i > 4;
        f[2 * i + 1] = input[i] & 0xf;
    }

    for (int i = 0; i < 36; i++) {
        f[1] ^= key[keyExpanded[8 * i + 0] ^ f[0]];
        f[3] ^= key[keyExpanded[8 * i + 1] ^ f[2]];
        f[5] ^= key[keyExpanded[8 * i + 2] ^ f[4]];
        f[7] ^= key[keyExpanded[8 * i + 3] ^ f[6]];

        f[8+1] ^= key[keyExpanded[8 * i + 4] ^ f[8+0]];
        f[8+3] ^= key[keyExpanded[8 * i + 5] ^ f[8+2]];
        f[8+5] ^= key[keyExpanded[8 * i + 6] ^ f[8+4]];
        f[8+7] ^= key[keyExpanded[8 * i + 7] ^ f[8+6]];

        if (i != 35) {
            for (int j = 0; j < 16; j++)
                f2[j] = f[keyShuffle[j]];
            memcpy(f, f2, 16);
        }
    }

    for (int i = 0; i < 8; i++) {
        output[i] = (f[2 * i] << 4) | f[2 * i + 1];
    }
}
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-11-12-SECCONQuals/eldercmp/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/eldercmp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
