# OS-S V1.17

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9FBCA7F2A4946AA8`
> Repository: apoirrier/CTFs-writeups
> Original path: DGHack2021/Reverse/OSS117.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Reverse/OSS117.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** DGHack 2021
**Difficulty:** 

## Description

The OS image seems to be a custom-made OS that we can launch with QEMU. We can also choose a CPU. This is what I get when I launch the program. I first tried to reverse the program statically but could not achieve it. From my understanding, the program starts in 16-bit mode real, then takes the code and copies it on another part of the memory, and runs it in 32-bit protected mode. To debug the program with gdb, launch the QEMU system with -s -S as additional parameters. On another console, launch gdb and type target remote localhost:1234 to connect to the process. The actual start of the program will be at address 0x7c00 so I set a breakpoint there, and then advanced in the program using breakpoints (b * address) and continue (c). To disassemble code, I'm using x/20i address or x/20i $pc to disassemble at the current address (you can replace 20 instructions to whatever value you want). G

## Concept

Reproduce the documented solution for OS-S V1.17 and recover the flag.

## Objective

Reproduce the documented solution for OS-S V1.17 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Part one
- Part one (command 2)
- Part one (command 3)
- Part 2

## Tools

python, pwntools, gdb, strings, file, ghidra

## Phases

### analysis: Part one

Function 0x1448 has the following code: There are 3 function calls: function 0x1ce0 reads the input, function 0x1029 transforms the input, function 0x257c compares the transformed input with some stored data. If the password is not correct, the jump is not taken and we get an error message and the program stops. I simulated to get the correct message by jumping to 0x14d3 (by typing jump * 0x14d3 when I was on the je instruction), and the flag appears (a fake flag of course, the real one is on th

Documented artifact:
; [REDACTED, it just prints the remaining lines]
0x1492:	push   0x50
0x1494:	push   rsi
0x1495:	call   0x1ce0
0x149a:	pop    rcx
0x149b:	pop    rbx
0x149c:	lea    ebx,[rbp-0x58]
0x149f:	push   rbx
0x14a0:	push   rsi
0x14a1:	mov    BYTE PTR [rbp-0x59],0x0
0x14a5:	call   0x1029
0x14aa:	add    esp,0xc
0x14ad:	push   0x4f
0x14af:	push   0x2be0
0x14b4:	push   rbx
0x14b5:	call   0x257c
0x14ba:	add    esp,0x10
0x14bd:	test   eax,eax
0x14bf:	je     0x14d3

### analysis: Part one (command 2)

Function 0x1448 has the following code: There are 3 function calls: function 0x1ce0 reads the input, function 0x1029 transforms the input, function 0x257c compares the transformed input with some stored data. If the password is not correct, the jump is not taken and we get an error message and the program stops. I simulated to get the correct message by jumping to 0x14d3 (by typing jump * 0x14d3 when I was on the je instruction), and the flag appears (a fake flag of course, the real one is on th

Documented artifact:
; First the function prequel
0x1029:	push   rbp
0x102a:	mov    ebp,esp
0x102c:	push   rdi
0x102d:	push   rsi
0x102e:	push   rbx

; local variables definitions
0x102f:	xor    ebx,ebx                      ; i = 0
0x1031:	sub    esp,0x28
0x1034:	mov    esi,DWORD PTR [rbp+0x8]      ; my_input
0x1037:	mov    edi,DWORD PTR [rbp+0xc]      ; other
; other is an array given as parameter
; its initial content are actually unimportant

; rbp-0x1c = strlen(my_input)
0x103a:	push   rsi
0x103b:	call   0x236f
0x1040:	add    esp,0x10
0x1043:	mov    DWORD PTR [rbp-0x1c],eax

; main loop
; while i < strlen(my_input)
0x1046:	cmp    ebx,DWORD PTR [rbp-0x1c]
0x1049:	jg     0x10a2

    ; eax = i//3 and edx = i%3
    0x104b:	mov    eax,ebx
    0x104d:	mov    ecx,0x3
    0x1052:	cdq    
    0x1053:	idiv   ecx

    ; al = my_input[i]
    0x1055:	mov    al,BYTE PTR [rsi+rbx*1]

    ; ecx = &other[i]
    0x1058:	lea    ecx,[rdi+rbx*1]

    ; comparisons on i%3 that lead to the different if

### analysis: Part one (command 3)

Function 0x1448 has the following code: There are 3 function calls: function 0x1ce0 reads the input, function 0x1029 transforms the input, function 0x257c compares the transformed input with some stored data. If the password is not correct, the jump is not taken and we get an error message and the program stops. I simulated to get the correct message by jumping to 0x14d3 (by typing jump * 0x14d3 when I was on the je instruction), and the flag appears (a fake flag of course, the real one is on th

```python
for i in range(len(my_input)):
    if i%3 == 0:
        other[i] = my_input[i] ^ 0x42
        other[i] = rol(other[i], i)
    elif i%3 == 1:
        other[i] = my_input[i] ^ my_input[i-1]
        other[i] = ror(other[i], i)
    else:
        other[i] = my_input[i] ^ my_input[i-1]
        other[i] = rol(other[i], my_input[i-1])
```

### analysis: Part 2

After the first part, a message writes itself on the screen: Verification de l'intégrité matérielle .. Intégrité matérielle compromise No input is required, so I guess the second part of the challenge will be to choose the correct CPU. Let's dive into the code. Once again, the comparison for printing the second flag is a je instruction. The flag is set in function 0x1290 whose code is: The code is really easy to understand: first there is a call to cpuid 0, then registers need to be ebx = 0x4252

Documented artifact:
0x13d1:	push   rbp
0x13d2:	mov    ebp,esp
0x13d4:	sub    esp,0x10
0x13d7:	push   0x32
0x13d9:	push   0x279d
0x13de:	call   0x1b85
0x13e3:	pop    rdx
0x13e4:	pop    rcx
0x13e5:	push   0xc8
0x13ea:	push   0x277d
0x13ef:	call   0x1b85
0x13f4:	call   0x1290
0x13f9:	add    esp,0x10
0x13fc:	rex.W je 0x1411

**Expected:** returns the CPU's manufacturer ID string – a twelve-character ASCII string stored in EBX, EDX, ECX (in that order).

### analysis: Part 2 (command 2)

After the first part, a message writes itself on the screen: Verification de l'intégrité matérielle .. Intégrité matérielle compromise No input is required, so I guess the second part of the challenge will be to choose the correct CPU. Let's dive into the code. Once again, the comparison for printing the second flag is a je instruction. The flag is set in function 0x1290 whose code is: The code is really easy to understand: first there is a call to cpuid 0, then registers need to be ebx = 0x4252

Documented artifact:
0x1290:	xor    eax,eax
0x1292:	cpuid  
0x1294:	cmp    ebx,0x42524142
0x129a:	jne    0x12d7
0x129c:	cmp    ecx,0x5255454c
0x12a2:	jne    0x12d7
0x12a4:	cmp    edx,0x4c49554f
0x12aa:	jne    0x12d7
0x12ac:	xor    eax,eax
0x12ae:	rex cpuid 
0x12b1:	cmp    eax,0x10673
0x12b6:	jne    0x12d7
0x12b8:	cmp    ebx,0x800
0x12be:	jne    0x12d7
0x12c0:	cmp    ecx,0x82882000
0x12c6:	jne    0x12d7
0x12c8:	cmp    edx,0x78be9fd
0x12ce:	jne    0x12d7
0x12d0:	mov    eax,0x1
0x12d5:	jmp    0x12dc
0x12d7:	mov    eax,0x0
0x12dc:	ret

**Expected:** returns the CPU's manufacturer ID string – a twelve-character ASCII string stored in EBX, EDX, ECX (in that order).

### analysis: Part 2 (command 3)

After the first part, a message writes itself on the screen: Verification de l'intégrité matérielle .. Intégrité matérielle compromise No input is required, so I guess the second part of the challenge will be to choose the correct CPU. Let's dive into the code. Once again, the comparison for printing the second flag is a je instruction. The flag is set in function 0x1290 whose code is: The code is really easy to understand: first there is a call to cpuid 0, then registers need to be ebx = 0x4252

Documented artifact:
Westmere,vendor=BARBOUILLEUR,stepping=3,model=23,family=6,-sse3,-pclmulqdq,-ssse3,-sse4.2,-apic,-mtrr

**Expected:** returns the CPU's manufacturer ID string – a twelve-character ASCII string stored in EBX, EDX, ECX (in that order).

### analysis: Part 3

Let's reverse the function for the third part: Some sentences are printed, then I can enter my input in function 0x1ce0. It is put in rbx and my input is then called: I can enter arbitrary shellcode. My goal is thus to know to which function I want to jump. To know that, I have extracted the program data in gdb with: And then I imported the binary in Ghidra. By looking at the strings defined in the program, I easily find the addresses containing the two parts of the flag. The following Python co

Documented artifact:
0x150f:	push   rbp
0x1510:	mov    ebp,esp
0x1512:	push   rbx
0x1513:	lea    ebx,[rbp-0x408]
0x1519:	sub    esp,0x410
0x151f:	push   0x28e7
0x1524:	call   0x1b58
0x1529:	mov    DWORD PTR [rsp],0x2896
0x1530:	call   0x1b58
0x1535:	pop    rax
0x1536:	pop    rdx
0x1537:	push   0x400
0x153c:	push   rbx
0x153d:	call   0x1ce0
0x1542:	call   rbx
0x1544:	mov    ebx,DWORD PTR [rbp-0x4]
0x1547:	add    esp,0x10
0x154a:	leave  
0x154b:	ret

### analysis: Part 3 (command 2)

Let's reverse the function for the third part: Some sentences are printed, then I can enter my input in function 0x1ce0. It is put in rbx and my input is then called: I can enter arbitrary shellcode. My goal is thus to know to which function I want to jump. To know that, I have extracted the program data in gdb with: And then I imported the binary in Ghidra. By looking at the strings defined in the program, I easily find the addresses containing the two parts of the flag. The following Python co

```bash
dump binary memory out.bin 0x1000 0x5000
```

### analysis: Part 3 (command 3)

Let's reverse the function for the third part: Some sentences are printed, then I can enter my input in function 0x1ce0. It is put in rbx and my input is then called: I can enter arbitrary shellcode. My goal is thus to know to which function I want to jump. To know that, I have extracted the program data in gdb with: And then I imported the binary in Ghidra. By looking at the strings defined in the program, I easily find the addresses containing the two parts of the flag. The following Python co

```python
from pwn import *
from pow import solve_challenge

sh = remote("ossv117.chall.malicecyber.com", 4993)
print(sh.recvuntil(b"You can run the solver with:\n").decode())
challenge = sh.recvline().decode()
print(challenge)

proof_of_work = solve_challenge(challenge.split("solve ")[1])
print(proof_of_work)

print(sh.recvuntil(b"Solution?").decode())
sh.sendline(proof_of_work.encode())

print(sh.recvuntil(b"processeur ? [O/N] :").decode())
sh.sendline(b"O")

print(sh.recvuntil(b"Configuration cpu:").decode())
sh.sendline(b"Westmere,vendor=BARBOUILLEUR,stepping=3,model=23,family=6,-sse3,-pclmulqdq,-ssse3,-sse4.2,-apic,-mtrr")

print(sh.recvuntil(b"> ").decode())
sh.sendline(b"Vous savez, moi je ne crois pas qu'il y ait de bon ou de mauvais mot de passe.")

FIRST_PART = 0x21ad
SECOND_PART = 0x158d
code = """
xor eax, eax
mov ax,0x158d
jmp eax
"""

print(sh.recvuntil(b"> ").decode())
sh.sendline(asm(code))

sh.interactive()
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `DGHack2021/Reverse/OSS117.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Reverse/OSS117.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
