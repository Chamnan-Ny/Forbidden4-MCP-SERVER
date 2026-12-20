# Reverse Engineering

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7EC06A776B2AB560`
> Repository: 0xsyr0/Awesome-Cybersecurity-Handbooks
> Original path: handbooks/07_reverse_engineering.md
> Source: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/07_reverse_engineering.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Integer/pointer args: RCX, RDX, R8, R9, then stack. Return: RAX. Callee-saved: RBX, RBP, RDI, RSI, R12–R15. Caller reserves 32 bytes of shadow space on stack for callees. No red zone.

## Concept

Integer/pointer args: RCX, RDX, R8, R9, then stack. Return: RAX. Callee-saved: RBX, RBP, RDI, RSI, R12–R15. Caller reserves 32 bytes of shadow space on stack for callees. No red zone.

## Objective

Reproduce the documented solution for Reverse Engineering and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Data Movement
- Arithmetic
- Logic / Bitwise
- Comparison & Jumps

## Tools

curl, python, gdb, checksec, strings, file, binwalk, cyberchef, ghidra, ida, radare2, x64dbg

## Phases

### analysis: Data Movement

Perform the documented Data Movement step.

```asm
; NASM (Intel)                  ; GAS (AT&T)
mov eax, ebx                    movl %ebx, %eax        ; eax = ebx
mov eax, [ebx]                  movl (%ebx), %eax      ; eax = value at memory[ebx]
mov [ebx], eax                  movl %eax, (%ebx)      ; memory[ebx] = eax
lea eax, [ebx+4]                leal 4(%ebx), %eax     ; load effective address (eax = ebx+4)
xchg eax, ebx                   xchgl %eax, %ebx       ; swap values
```

### analysis: Arithmetic

Perform the documented Arithmetic step.

```asm
; NASM (Intel)                  ; GAS (AT&T)
add eax, 5                      addl $5, %eax          ; eax = eax + 5
sub eax, ebx                    subl %ebx, %eax        ; eax = eax - ebx
inc eax                         incl %eax              ; eax = eax + 1
dec ebx                         decl %ebx              ; ebx = ebx - 1
imul eax, ebx                   imull %ebx, %eax       ; signed multiply
idiv ecx                        idivl %ecx             ; signed divide (EAX/ECX, remainder in EDX)
neg eax                         negl %eax              ; two's complement negate
adc eax, ebx                    adcl %ebx, %eax        ; add with carry
sbb eax, ebx                    sbbl %ebx, %eax        ; sub with borrow
```

### analysis: Logic / Bitwise

Perform the documented Logic / Bitwise step.

```asm
; NASM (Intel)                  ; GAS (AT&T)
and eax, ebx                    andl %ebx, %eax        ; bitwise AND
or eax, 1                       orl $1, %eax           ; bitwise OR
xor eax, eax                    xorl %eax, %eax        ; clear register (eax = 0)
not eax                         notl %eax              ; bitwise NOT
shl eax, 1                      shll $1, %eax          ; shift left
shr eax, 1                      shrl $1, %eax          ; shift right (logical)
sar eax, 1                      sarl $1, %eax          ; shift right (arithmetic)
rol eax, 1                      roll $1, %eax          ; rotate left
ror eax, 1                      rorl $1, %eax          ; rotate right
bt eax, 5                       btl $5, %eax           ; bit test -> CF
```

### analysis: Comparison & Jumps

Perform the documented Comparison & Jumps step.

```asm
; NASM (Intel)                  ; GAS (AT&T)
cmp eax, ebx                    cmpl %ebx, %eax        ; compare (sets flags)
test eax, eax                   testl %eax, %eax       ; logical AND for flags (check zero)
je label                        je label               ; jump if equal
jne label                       jne label              ; jump if not equal
jg label                        jg label               ; jump if greater (signed)
jl label                        jl label               ; jump if less (signed)
jge label                       jge label              ; jump if greater/equal (signed)
jle label                       jle label              ; jump if less/equal (signed)
ja label                        ja label               ; jump if above (unsigned)
jb label                        jb label               ; jump if below (unsigned)
jmp label                       jmp label              ; unconditional jump
```

### analysis: Stack Operations

Perform the documented Stack Operations step.

```asm
; NASM (Intel)                  ; GAS (AT&T)
push eax                        pushl %eax             ; push eax onto stack
pop ebx                         popl %ebx              ; pop stack into ebx
pushad                          pushal                 ; push all general registers
popad                           popal                  ; pop all general registers
enter 8,0                       enter $8, $0           ; setup stack frame (like function prologue)
leave                           leave                  ; restore stack frame (function epilogue)
```

### analysis: Loops

Perform the documented Loops step.

```asm
; NASM (Intel)                  ; GAS (AT&T)
loop label                      loop label             ; decrement ecx, jump if ecx != 0
jecxz label                     jecxz label            ; jump if ecx == 0
```

### analysis: Procedure Calls

Perform the documented Procedure Calls step.

```asm
; NASM (Intel)                  ; GAS (AT&T)
call func                       call func              ; push return addr, jump to func
ret                             ret                    ; return from procedure
```

### analysis: Example Function

Perform the documented Example Function step.

```asm
; NASM (Intel)                          ; GAS (AT&T)
function:                               function:
    push ebp                            pushl %ebp
    mov ebp, esp                        movl %esp, %ebp
    sub esp, 16                         subl $16, %esp       ; allocate local space
    mov eax, [ebp+8]                    movl 8(%ebp), %eax   ; load first argument
    add eax, [ebp+12]                   addl 12(%ebp), %eax  ; add second argument
    leave                               leave
    ret                                 ret
```

### flag_recovery: Flags (RFLAGS)

CF, PF, AF, ZF, SF, OF, DF, IF (used by Jcc/SETcc/CMOVcc) Data Movement Zero-extension Rule Any write to a 32-bit register (e.g., EAX) zeroes the upper 32 bits of its 64-bit parent (RAX).

```asm
; NASM (Intel)                         ; GAS (AT&T)
mov rax, rbx                           movq %rbx, %rax             ; copy
mov rax, [rbx]                         movq (%rbx), %rax           ; load qword
mov [rbx], rax                         movq %rax, (%rbx)           ; store qword
movzx eax, byte [rcx]                  movzbl (%rcx), %eax         ; zero-extend 8->32
movsx rax, word [rcx]                  movswq (%rcx), %rax         ; sign-extend 16->64
mov rax, 0x1122334455667788            movabsq $0x1122334455667788, %rax
lea rdx, [rcx+rax*4+8]                 leaq 8(%rcx,%rax,4), %rdx   ; address calc (no mem touch)
xchg rax, rbx                          xchgq %rax, %rbx            ; swap
```

### analysis: Arithmetic

Perform the documented Arithmetic step.

```asm
; NASM (Intel)                         ; GAS (AT&T)
add rax, rbx                           addq %rbx, %rax
sub rax, 8                             subq $8, %rax
inc rax                                incq %rax                   ; (does not affect CF)
dec rbx                                decq %rbx
imul rax, rbx                          imulq %rbx, %rax            ; signed multiply low in rax
imul rax, rbx, 10                      imulq $10, %rbx, %rax       ; rax = rbx*10
mul rbx                                mulq %rbx                   ; unsigned: RDX:RAX = RAX*RBX
idiv rcx                               idivq %rcx                  ; signed: (RDX:RAX)/RCX -> RAX,RDX
neg rax                                negq %rax
adc rax, rbx                           adcq %rbx, %rax
sbb rax, rbx                           sbbq %rbx, %rax
```

### analysis: Logic / Bitwise / Shifts

Perform the documented Logic / Bitwise / Shifts step.

```asm
; NASM (Intel)                         ; GAS (AT&T)
and rax, rbx                           andq %rbx, %rax
or rax, 1                              orq $1, %rax
xor rax, rax                           xorq %rax, %rax             ; clear register
not rax                                notq %rax
shl rax, 1                             shlq $1, %rax
shr rax, 1                             shrq $1, %rax
sar rax, 1                             sarq $1, %rax
rol rax, 1                             rolq $1, %rax
ror rax, 1                             rorq $1, %rax
bt rax, 5                              btq $5, %rax                ; bit test -> CF
```

### analysis: Compare / Test / Conditional Moves & Sets

Perform the documented Compare / Test / Conditional Moves & Sets step.

```asm
; NASM (Intel)                         ; GAS (AT&T)
cmp rax, rbx                           cmpq %rbx, %rax
test rax, rax                          testq %rax, %rax
cmovz rax, rbx                         cmovzq %rbx, %rax           ; aka cmove
cmovnz rax, rcx                        cmovnzq %rcx, %rax
setl al                                setl %al                    ; less (signed)
seta al                                seta %al                    ; above (unsigned)
```

## Source

- Repository: `0xsyr0/Awesome-Cybersecurity-Handbooks`
- Path: `handbooks/07_reverse_engineering.md`
- Commit: `c5672bdd871a4f128abb237eaf677770874d5651`
- URL: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/07_reverse_engineering.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
