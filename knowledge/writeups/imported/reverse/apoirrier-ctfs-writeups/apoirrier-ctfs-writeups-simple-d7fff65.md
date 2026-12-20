# Simple

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-95E402223DF467E5`
> Repository: apoirrier/CTFs-writeups
> Original path: SharkyCTF2020/Reversing/Simple.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Reversing/Simple.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SharkyCTF 2020
**Difficulty:** 

## Description

We are given an asm file: The objective is to find the input which returns 1.

## Concept

Reproduce the documented solution for Simple and recover the flag.

## Objective

Reproduce the documented solution for Simple and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Headers
- Headers (command 2)
- Reading arguments
- Reading arguments (command 2)

## Tools

python, file

## Phases

### analysis: Headers

Let's translate this file in regular language. This section instantiates two arrays with some data in it. defines the main function.

Documented artifact:
BITS 64

SECTION .rodata
        some_array db 10,2,30,15,3,7,4,2,1,24,5,11,24,4,14,13,5,6,19,20,23,9,10,2,30,15,3,7,4,2,1,24
        the_second_array db 0x57,0x40,0xa3,0x78,0x7d,0x67,0x55,0x40,0x1e,0xae,0x5b,0x11,0x5d,0x40,0xaa,0x17,0x58,0x4f,0x7e,0x4d,0x4e,0x42,0x5d,0x51,0x57,0x5f,0x5f,0x12,0x1d,0x5a,0x4f,0xbf
        len_second_array equ $ - the_second_array

### analysis: Headers (command 2)

Let's translate this file in regular language. This section instantiates two arrays with some data in it. defines the main function.

Documented artifact:
SECTION .text
    GLOBAL main

main:

### analysis: Reading arguments

Here the code reads the arguments. In C language, main function takes two parameters: argc is the number of arguments, argv is an array containing the arguments. First argument is always the command used to launch the program. Therefore this piece of code takes the first argument which is on the stack (pointed by argc) and puts its value (the brackets indicate we take the value and not the address [rsp]) into register rdx. We compare it to 2: if it is not equal, jump to label exit which is at th

Documented artifact:
mov rdx, [rsp]
        cmp rdx, 2
        jne exit
        mov rsi, [rsp+0x10]

### analysis: Reading arguments (command 2)

Here the code reads the arguments. In C language, main function takes two parameters: argc is the number of arguments, argv is an array containing the arguments. First argument is always the command used to launch the program. Therefore this piece of code takes the first argument which is on the stack (pointed by argc) and puts its value (the brackets indicate we take the value and not the address [rsp]) into register rdx. We compare it to 2: if it is not equal, jump to label exit which is at th

```c
int main(int argc, char** argv)
```

### analysis: Reading arguments (command 3)

Here the code reads the arguments. In C language, main function takes two parameters: argc is the number of arguments, argv is an array containing the arguments. First argument is always the command used to launch the program. Therefore this piece of code takes the first argument which is on the stack (pointed by argc) and puts its value (the brackets indicate we take the value and not the address [rsp]) into register rdx. We compare it to 2: if it is not equal, jump to label exit which is at th

```c
int main(int argc, char **argv) {
    if(argc != 2)
        goto exit;
    char* rsi = argv[1];
}
```

### analysis: Exit

And the exit label: This is a system call. The number of the syscall is given by rax. 60 is exit (see list of syscalls). The argument passed to exit is put into rdi (see argument registers). So this code translates as: Therefore we need to pass exactly one argument. Let's continue.

Documented artifact:
exit:
        mov rdi, 0
        mov rax, 60
        syscall

### analysis: Exit (command 2)

And the exit label: This is a system call. The number of the syscall is given by rax. 60 is exit (see list of syscalls). The argument passed to exit is put into rdi (see argument registers). So this code translates as: Therefore we need to pass exactly one argument. Let's continue.

```c
exit(0);
```

### analysis: Length

At this point, rsi is a pointer to our input. We copy this pointer into rdx, set rcx to zero. Then, while the value pointed to by rdx is not 0 (which is also the code for end of string), we increment rcx by one and go to next character. This code translates as: At the end of this piece of code, rcx holds the length of our input.

Documented artifact:
mov rdx, rsi
        mov rcx, 0
l1:
        cmp byte [rdx], 0
        je follow_the_label
        inc rcx
        inc rdx
        jmp l1
follow_the_label:

### analysis: Length (command 2)

At this point, rsi is a pointer to our input. We copy this pointer into rdx, set rcx to zero. Then, while the value pointed to by rdx is not 0 (which is also the code for end of string), we increment rcx by one and go to next character. This code translates as: At the end of this piece of code, rcx holds the length of our input.

```c
char *rdx = rsi;
int rcx = 0;
while(true) {
    if(*rdx == 0)
        break;
    rcx++;
    rdx++;
}
```

### analysis: Actual computation

When first entering this block, rsi contains a pointer to our input and rcx the length of our input. If I were to translate it line by line, without typing the variables (and therefore without casting things), this would give: We can write this in more standard C code as:

Documented artifact:
follow_the_label:
        mov al, byte [rsi+rcx-1]
        mov rdi,  some_array
        mov rdi, [rdi+rcx-1]
        add al, dil
        xor rax, 42
        mov r10, the_second_array
        add r10, rcx
        dec r10
        cmp al, byte [r10]
        jne exit
        dec rcx
        cmp rcx, 0
        jne follow_the_label

### analysis: Actual computation (command 2)

When first entering this block, rsi contains a pointer to our input and rcx the length of our input. If I were to translate it line by line, without typing the variables (and therefore without casting things), this would give: We can write this in more standard C code as:

```c
label follow_the_label;
    a = rsi[rcx-1]; // mov al, byte [rsi+rcx-1]
    d = some_array[rcx-1]; // mov rdi,  some_array; mov rdi, [rdi+rcx-1]
    a += d; //add al, dil (because dil is low 8 bits of rdi)
    a ^= 42; //al is low 8 bits of rax
    r10 = the_second_array[rcx-1]; // mov r10, the_second_array; add r10, rcx; dec r10;
    if(a != r10) // cmp al, byte [r10]
        goto exit; // jne exit
    rcx--; //dec rcx
    if(rcx != 0) // cmp rcx, 0
        goto follow_the_label; // jne follow_the_label
```

### analysis: Actual computation (command 3)

When first entering this block, rsi contains a pointer to our input and rcx the length of our input. If I were to translate it line by line, without typing the variables (and therefore without casting things), this would give: We can write this in more standard C code as:

```c
for(int i=rcx-1; i>=0; --i) {
    int a = (int)(input[i] + some_array[i]) ^ 42;
    if(a != the_second_array[i])
        exit(0);
}
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `SharkyCTF2020/Reversing/Simple.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Reversing/Simple.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
