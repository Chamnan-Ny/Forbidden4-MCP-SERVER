# OBJECTIVE 6 - Shellcode Primer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44D30CBA004C4799`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2021
> Original path: OBJECTIVE 06 - Shellcode Primer.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/OBJECTIVE%2006%20-%20Shellcode%20Primer.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** SANS Holiday Hack Challenge 2021
**Difficulty:** 

## Description

Complete the Shellcode Primer in Jack’s Office. According to the last challenge, what is the secret to KringleCon success? “All of our speakers and organizers, providing the gift of _, free to the community.” Talk to Chimney Scissorsticks in the NetWars are for hints.

## Concept

Complete the Shellcode Primer in Jack’s Office. According to the last challenge, what is the secret to KringleCon success? “All of our speakers and organizers, providing the gift of _, free to the community.” Talk to Chimney Scissorsticks in the NetWars are for hints.

## Objective

Reproduce the documented solution for OBJECTIVE 6 - Shellcode Primer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. Getting Started
- 4. Returning a Value
- 5. System Calls
- 6. Calling Into the Void

## Tools

python, file

## Phases

### analysis: 3. Getting Started

Welcome! Are you ready to learn how to write shellcode? We hope so! First, some tips: Comments are denoted with a semicolon (;) Don't forget to look at the debugger, line by line, if something is wrong Really, don't forget to read the error list! We check each place where you might go wrong in your code Your code for each level is saved in your browser, so you can leave and come back, refresh the page, and hop back to previous levels to borrow code This level currently fails to build because it

```nasm
ret
```

### analysis: 4. Returning a Value

Now that we have an empty function, we can start building some code! Let's learn what a *register* is. A register is like a variable, except there are a small number of them - you have about eight general purpose 64-bit integers registers on amd64 (we won't talk about floating point or other special registers): rax rbx rcx rdx rdi rsi rbp rsp All mathy stuff that a computer does (add, subtract, xor, etc) operates on registers, not directly on memory. So they're super important! Specific register

```nasm
mov rax, 1337
ret
```

**Expected:** returns, its return value is typically put in rax.

### analysis: 5. System Calls

If you've made it this far, I bet you're wondering how to make your shellcode *do* something! If you're familiar with Python, you might know how to use the open() function. If you know C, you might know the fopen() function. But what these and similar functions have in common is one thing: they're library code. And because shellcode needs to be self contained, we don't have (easy) access to library code! So how do we deal with that? Linux has something called a syscall, or system call. A syscall

```nasm
mov rax, 60
mov rdi, 99
syscall
```

**Expected:** returns the result in rax.

### analysis: 6. Calling Into the Void

Before we learn how to use the *Really Good* syscalls, let's try something fun: crash our shellcode on purpose! You might think I'm mad, but there's a method to my madness. Run the code below and watch what happens! No need to modify it, unless you want to. :) Be sure to look at the debugger to see what's going on! Especially notice the top of the stack at the ret instruction.

```nasm
push 0x12345678
ret
```

### analysis: 7. Getting RIP

What happened in the last exercise? Why did it crash at 0x12345678? And did you notice that 0x12345678 was on top of the stack when ret happened? The short story is this: call pushes the return address onto the stack, and ret jumps to it. Whaaaat?? This is going to be long, but hopefully will make it all clear! Let's back up a bit. At any given point, the instruction currently being executed is stored in a special register called the instruction pointer (rip), which you may also hear called a pr

```nasm
call place_below_the_nop
nop
place_below_the_nop:
pop rax
ret
```

**Expected:** return address onto the stack, and ret jumps to it.

### analysis: 8. Hello World!

So remember how last level, we got the address of nop and returned it? Did you see that nop execute? Nope! We jumped right over it, but stored its address en-route. What can we do by knowing our own address? Well, since shellcode is, by definition, self-contained, you can do other fun stuff like include data alongside the code! What if the return address isn't an instruction at all, but a string? For this next exercise, we include a plaintext string - 'Hello World' - as part of the code. It's ju

```nasm
call something
db 'Hello World',0
something:
pop rax
ret
```

**Expected:** returned it? Did you see that nop execute? Nope! We jumped right over it, but stored its address en-route.

### analysis: 9. Hello World!!

Remember syscalls? Earlier, we used them to call an exit. Now let's try another! This time, instead of getting a pointer to the string Hello World, we're going to print it to standard output (stdout). Have another look at the syscall table. Can you find sys_write, and use to to print the string Hello World! to stdout? Note: stdout's file descriptor is 1.

```nasm
call something
db 'Hello World!',0
something:
pop rsi
mov rax, 1
mov rdi,1
mov rdx, 12
syscall
ret
```

**Expected:** output (stdout).

### analysis: 10. Opening a File

We're getting dangerously close to do something interesting! How about that? Can you use the sys_open syscall to open /etc/passwd, then return the file handle (in rax)? Have another look at the syscall table. Can you call sys_open on the file /etc/passwd, then return the file handle? Here's the syscall table again.

```nasm
call placeholder
db '/etc/passwd',0
placeholder:
pop rdi

mov rax, 2
mov rsi, 0
mov rdx, 0
syscall
ret
```

**Expected:** return the file handle (in rax)? Have another look at the syscall table.

### analysis: 11. Reading a File

Do you feel ready to write some useful code? We hope so! You're mostly on your own this time! Don't forget that you can reference your solutions from other levels! For this exercise, we're going to read a specific file… let's say, /var/northpolesecrets.txt… and write it to stdout. No reason for the name, but since this is Jack Frost's troll-trainer, it might be related to a top-secret mission! Solving this is going to require three syscalls! Four if you decide to use sys_exit - you're welcome to

```nasm
call placeholder
db '/var/northpolesecrets.txt',0
placeholder:
pop rdi

mov rax, 2
mov rsi, 0
mov rdx, 0
syscall

push rax
sub rsp, 16
mov rax, 0
mov rdi, [rsp+16]
mov rsi, rsp
mov rdx, 138
syscall

mov rax, 1
mov rdi, 1
mov rdx, 138
syscall;

mov rax, 60
mov rdi, 0
syscall
```

**Expected:** return or exit, just don't forget to fix the stack if you return! First up, just like last exercise, call sys_open.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2021`
- Path: `OBJECTIVE 06 - Shellcode Primer.md`
- Commit: `c4aa4494b21d750b8922b0385edba9eb388ec02b`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/OBJECTIVE%2006%20-%20Shellcode%20Primer.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
