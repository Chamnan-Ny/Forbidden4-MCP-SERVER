# Csaw 2018 Tour of x86 pt 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7749DE61AC6A55C8`
> Repository: guyinatuxedo/nightmare
> Original path: modules/03-beginner_re/csaw18_x86tour_pt1/readme.md
> Source: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/03-beginner_re/csaw18_x86tour_pt1/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Line 129 is: This command is xoring the dh register with itself, and stores the value in the dh register. Due to how the binary operation xoring works, whenever you xor something by itself the result is 0. So the value of dh after line 129 executes is 0x0.

## Concept

Line 129 is: This command is xoring the dh register with itself, and stores the value in the dh register. Due to how the binary operation xoring works, whenever you xor something by itself the result is 0. So the value of dh after line 129 executes is 0x0.

## Objective

Reproduce the documented solution for Csaw 2018 Tour of x86 pt 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What is the value of dh after line 129 executes?
- What is the value of gs after line 145 executes?
- What is the value of si after line 151 executes?
- What is the value of ax after line 169 executes?

## Tools

strings, file

## Phases

### analysis: What is the value of dh after line 129 executes?

Line 129 is: This command is xoring the dh register with itself, and stores the value in the dh register. Due to how the binary operation xoring works, whenever you xor something by itself the result is 0. So the value of dh after line 129 executes is 0x0.

Documented artifact:
xor dh, dh  ; <- Question 1

**Expected:** the result is 0.

### analysis: What is the value of gs after line 145 executes?

Line 145 is: With this instruction the contents of the dx register get moved into the gs register. So we need to know the contents of the dx register. Looking a bit further up in the code, we see this (lines 131 and 132): Here we see that the value 0xffff is moved into the dx register, then not. When not is applied to a value, the bits are flopped. And since with the value 0xffff, all of the bits are 1s (for 16 bit values), the result of dx will be zero. Also we see that between lines 132 and 14

Documented artifact:
mov gs, dx ; to use them to help me clear     <- Question 2

**Expected:** mov dx, 0xffff  ; Hexadecimal
  not dx

### analysis: What is the value of si after line 151 executes?

Line 151 is: So for this just moves the value of the Stack Pointer register into the Source Index register. In order to know what the value of si is after this, we need to know what the value of sp is. Looking up in the code, we see this on line 149: So we know that the value of the sp register is equal to that of the cx register. Looking further up in the code, we see a comment telling us what it is (line 144): And when we look at line 107, we can see where the register cx gets the value 0x0 as

Documented artifact:
mov si, sp ; Source Index       <- Question 3

**Expected:** mov sp, cx ; Stack Pointer
...
mov fs, cx ; already zero, I'm just going
...
mov cx, 0 ; The other two values get overwritten regardless, the value of ch and cl (the two components that make up cx) after this instruction are both 0, not 1.

### analysis: What is the value of ax after line 169 executes?

Lines 168-169 are: This moves the value 0x0e into the ah register, and moves the value 0x74 (hex for t) into the al register. Now the question asks about the ax register, which is a 16 bit register, comprised of the two 8 bit registers al and ah. Here is how this works: 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 0 The diagram above shows the 16 bits of the ax register. The lower 8 bits are comprised of the al register. The higher 8 bits are comprised of the ah register. Since the al register is equal t

Documented artifact:
mov al, 't'
  mov ah, 0x0e      ; <- question 4

**Expected:** shows the 16 bits of the ax register.

### analysis: What is the value of ax after line 199 executes for the first time?

Line 199 is: So we see here that the value 0x0e is loaded into the ah register. So from the previous question, we know that the higher 8 bits of the ax register must be equal to 0x0e. That just leaves the question of the lower 8 bits. Looking at line 197 tells us the value which will be stored in the al register (lower 8 bits): Looking here we can see that the dereferenced value of si is moved into al. So whatever value si is pointing to, is now the new value in the al register. Looking at line

Documented artifact:
mov ah, 0x0e  ; <- Question 5!

**Expected:** mov si, ax  ; We have no syntactic way of passing parameters, so I'm just going to pass the first argument of a function through ax - the string to print.
...
; First let's define a string to print, but remember...now we're defining junk data in the middle of code, so we need to jump around it so there's no attempt to decode our text string
  mov ax, .string_to_print

### analysis: What is the value of ax after line 199 executes for the first time? (command 2)

Line 199 is: So we see here that the value 0x0e is loaded into the ah register. So from the previous question, we know that the higher 8 bits of the ax register must be equal to 0x0e. That just leaves the question of the lower 8 bits. Looking at line 197 tells us the value which will be stored in the al register (lower 8 bits): Looking here we can see that the dereferenced value of si is moved into al. So whatever value si is pointing to, is now the new value in the al register. Looking at line

Documented artifact:
mov al, [si]  ; Since this is treated as a dereference of si, we are getting the BYTE AT si... `al = *si`

**Expected:** mov si, ax  ; We have no syntactic way of passing parameters, so I'm just going to pass the first argument of a function through ax - the string to print.
...
; First let's define a string to print, but remember...now we're defining junk data in the middle of code, so we need to jump around it so there's no attempt to decode our text string
  mov ax, .string_to_print

### analysis: What is the value of ax after line 199 executes for the first time? (command 3)

Line 199 is: So we see here that the value 0x0e is loaded into the ah register. So from the previous question, we know that the higher 8 bits of the ax register must be equal to 0x0e. That just leaves the question of the lower 8 bits. Looking at line 197 tells us the value which will be stored in the al register (lower 8 bits): Looking here we can see that the dereferenced value of si is moved into al. So whatever value si is pointing to, is now the new value in the al register. Looking at line

Documented artifact:
.string_to_print: db "acOS", 0x0a, 0x0d, "  by Elyk", 0x00  ; label:

**Expected:** mov si, ax  ; We have no syntactic way of passing parameters, so I'm just going to pass the first argument of a function through ax - the string to print.
...
; First let's define a string to print, but remember...now we're defining junk data in the middle of code, so we need to jump around it so there's no attempt to decode our text string
  mov ax, .string_to_print

## Source

- Repository: `guyinatuxedo/nightmare`
- Path: `modules/03-beginner_re/csaw18_x86tour_pt1/readme.md`
- Commit: `c1d643aeade6893944fea413694dbd46f56fa197`
- URL: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/03-beginner_re/csaw18_x86tour_pt1/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
