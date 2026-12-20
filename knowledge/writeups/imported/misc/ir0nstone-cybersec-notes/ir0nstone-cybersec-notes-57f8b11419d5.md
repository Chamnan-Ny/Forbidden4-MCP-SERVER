# Calling Conventions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8C2BC422F1F7ABC`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/stack/return-oriented-programming/calling-conventions.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/return-oriented-programming/calling-conventions.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

{% file src="../../../.gitbook/assets/calling-conventions-one-param.zip" caption="Calling Conventions - One Parameter" %}

## Concept

{% file src="../../../.gitbook/assets/calling-conventions-one-param.zip" caption="Calling Conventions - One Parameter" %}

## Objective

Reproduce the documented solution for Calling Conventions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Source
- Analysing 32-bit
- Analysing 64-bit

## Tools

file, radare2

## Phases

### exploitation: Source

Let's have a quick look at the source: Pretty simple. If we run the 32-bit and 64-bit versions, we get the same output: Just what we expected.

```c
#include 

void vuln(int check) {
    if(check == 0xdeadbeef) {
        puts("Nice!");
    } else {
        puts("Not nice!");
    }
}

int main() {
    vuln(0xdeadbeef);
    vuln(0xdeadc0de);
}
```

**Expected:** Nice!
Not nice!

### analysis: Analysing 32-bit

Let's open the binary up in radare2 and disassemble it. If we look closely at the calls to sym.vuln, we see a pattern: We literally push the parameter to the stack before calling the function. Let's break on sym.vuln. The first value there is the return pointer that we talked about before - the second, however, is the parameter. This makes sense because the return pointer gets pushed during the call, so it should be at the top of the stack. Now let's disassemble sym.vuln. Here I'm showing the fu

**Expected:** $ r2 -d -A vuln-32
$ s main; pdf

0x080491ac      8d4c2404       lea ecx, [argv]
0x080491b0      83e4f0         and esp, 0xfffffff0
0x080491b3      ff71fc         push dword [ecx - 4]
0x080491b6      55             push ebp
0x080491b7      89e5           mov ebp, esp
0x080491b9      51             push ecx
0x080491ba      83ec04         sub esp, 4
0x080491bd      e832000000     call sym.__x86.get_pc_thunk.ax
0x080491c2      053e2e0000     add eax, 0x2e3e
0x080491c7      83ec0c         sub esp, 0xc
0x080491ca      68efbeadde     push 0xdeadbeef
0x080491cf      e88effffff     call sym.vuln
0x080491d4      83c410         add esp, 0x10
0x080491d7      83ec0c         sub esp, 0xc
0x080491da      68dec0adde     push 0xdeadc0de
0x080491df      e87effffff     call sym.vuln
0x080491e4      83c410         add esp, 0x10
0x080491e7      b800000000     mov eax, 0
0x080491ec      8b4dfc         mov ecx, dword [var_4h]
0x080491ef      c9             leave
0x080491f0      8d61fc         lea esp, [ecx 
...
push 0xdeadbeef
call sym.vuln
[...]
push 0xdeadc0de
call sym.vuln
...
[0x080491ac]> db sym.vuln
[0x080491ac]> dc
hit breakpoint at: 8049162
[0x08049162]> pxw @ esp
0xffdeb54c      0x080491d4 0xde

### analysis: Analysing 64-bit

Let's disassemble main again here. Hohoho, it's different. As we mentioned before, the parameter gets moved to rdi \(in the disassembly here it's edi, but edi is just the lower 32 bits of rdi, and the parameter is only 32 bits long, so it says EDI instead\). If we break on sym.vuln again we can check rdi with the command {% hint style="info" %} Just dr will display all registers {% endhint %} Awesome. {% hint style="info" %} Registers are used for parameters, but the return address is still push

**Expected:** 0x00401153      55             push rbp
0x00401154      4889e5         mov rbp, rsp
0x00401157      bfefbeadde     mov edi, 0xdeadbeef
0x0040115c      e8c1ffffff     call sym.vuln
0x00401161      bfdec0adde     mov edi, 0xdeadc0de
0x00401166      e8b7ffffff     call sym.vuln
0x0040116b      b800000000     mov eax, 0
0x00401170      5d             pop rbp
0x00401171      c3             ret
...
dr rdi
...
[0x00401153]> db sym.vuln 
[0x00401153]> dc
hit breakpoint at: 401122
[0x00401122]> dr rdi
0xdeadbeef

### exploitation: Source

Perform the documented Source step.

```c
#include 

void vuln(int check, int check2, int check3) {
    if(check == 0xdeadbeef && check2 == 0xdeadc0de && check3 == 0xc0ded00d) {
        puts("Nice!");
    } else {
        puts("Not nice!");
    }
}

int main() {
    vuln(0xdeadbeef, 0xdeadc0de, 0xc0ded00d);
    vuln(0xdeadc0de, 0x12345678, 0xabcdef10);
}
```

### analysis: 32-bit

We've seen the _full_ disassembly of an almost identical binary, so I'll only isolate the important parts. It's just as simple - push them in reverse order of how they're passed in. The reverse order becomes helpful when you db sym.vuln and print out the stack. So it becomes quite clear how more parameters are placed on the stack:

**Expected:** 0x080491dd      680dd0dec0     push 0xc0ded00d
0x080491e2      68dec0adde     push 0xdeadc0de
0x080491e7      68efbeadde     push 0xdeadbeef
0x080491ec      e871ffffff     call sym.vuln
[...]
0x080491f7      6810efcdab     push 0xabcdef10
0x080491fc      6878563412     push 0x12345678
0x08049201      68dec0adde     push 0xdeadc0de
0x08049206      e857ffffff     call sym.vuln
...
[0x080491bf]> db sym.vuln
[0x080491bf]> dc
hit breakpoint at: 8049162
[0x08049162]> pxw @ esp
0xffb45efc      0x080491f1 0xdeadbeef 0xdeadc0de 0xc0ded00d
...
return pointer        param1        param2        param3        [...]        paramN

### analysis: 64-bit

So as well as rdi, we also push to rdx and rsi \(or, in this case, their lower 32 bits\).

**Expected:** 0x00401170      ba0dd0dec0     mov edx, 0xc0ded00d
0x00401175      bedec0adde     mov esi, 0xdeadc0de
0x0040117a      bfefbeadde     mov edi, 0xdeadbeef
0x0040117f      e89effffff     call sym.vuln
0x00401184      ba10efcdab     mov edx, 0xabcdef10
0x00401189      be78563412     mov esi, 0x12345678
0x0040118e      bfdec0adde     mov edi, 0xdeadc0de
0x00401193      e88affffff     call sym.vuln

### analysis: Bigger 64-bit values

Just to show that it is in fact ultimately rdi and not edi that is used, I will alter the original one-parameter code to utilise a bigger number: If you disassemble main, you can see it disassembles to {% hint style="info" %} movabs can be used to encode the mov instruction for 64-bit instructions - treat it as if it's a mov. {% endhint %}

```c
#include 

void vuln(long check) {
    if(check == 0xdeadbeefc0dedd00d) {
        puts("Nice!");
    }
}

int main() {
    vuln(0xdeadbeefc0dedd00d);
}
```

**Expected:** movabs rdi, 0xdeadbeefc0ded00d
call sym.vuln

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/stack/return-oriented-programming/calling-conventions.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/return-oriented-programming/calling-conventions.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
