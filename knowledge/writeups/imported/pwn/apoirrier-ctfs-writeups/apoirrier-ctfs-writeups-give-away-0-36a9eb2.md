# Give Away 0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7C7B987D14F997F7`
> Repository: apoirrier/CTFs-writeups
> Original path: SharkyCTF2020/Pwn/GiveAway0.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Pwn/GiveAway0.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** SharkyCTF 2020
**Difficulty:** 

## Description

For this challenge we are given a binary file. Let's dissassemble it with Ghidra. The main function is the following: Let's have a look at vuln. This is a straightforward buffer overflow: we have a buffer with size 32, and we can input 0x32 characters. Therefore we can overflow the buffer to execute another piece of code. By analysing the binary with Ghidra, we also remark that there is a win_func function, which spawns a shell. The objective is to overflow the buffer to reach this function.

## Concept

Reproduce the documented solution for Give Away 0 and recover the flag.

## Objective

Reproduce the documented solution for Give Away 0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Attack
- Attack (command 2)

## Tools

netcat, python, gdb, file, ghidra

## Phases

### exploitation: Attack

Using file, we see we have a 64 bits program. Therefore ebp and the return address are coded on 64 bits. Let's verify locally if our exploit works. First let's create a simple payload: We fill the buffer with A, then add some characters that we can recognize easily. We run our program in gdb with this input (using r < out in gdb). We also put a breakpoint after the call to fgets (b * vuln+32). This is the stack seen in gdb. So let's replace the return address with the address of win_func (we can

```python
payload = b'A'*32 + b'11112222333344445555'
with open("out", "wb") as f:
    f.write(payload)
```

**Expected:** we see we have a 64 bits program.

### exploitation: Attack (command 2)

Using file, we see we have a 64 bits program. Therefore ebp and the return address are coded on 64 bits. Let's verify locally if our exploit works. First let's create a simple payload: We fill the buffer with A, then add some characters that we can recognize easily. We run our program in gdb with this input (using r < out in gdb). We also put a breakpoint after the call to fgets (b * vuln+32). This is the stack seen in gdb. So let's replace the return address with the address of win_func (we can

```python
payload = b'A'*32 + b'11112222' + b'\xa7\x06\x40\x00\x00\x00\x00\x00'
with open("out", "wb") as f:
    f.write(payload)
```

**Expected:** we see we have a 64 bits program.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `SharkyCTF2020/Pwn/GiveAway0.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Pwn/GiveAway0.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
