# Fuckzing reverse Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7BD9E77CA3ED5781`
> Repository: pwning/public-writeup
> Original path: ekoparty2016/rev250-fuckzing-reverse/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/ekoparty2016/rev250-fuckzing-reverse/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Ekoparty 2016
**Difficulty:** 

## Description

This challenge is a bit different than other reversing challenges. Instead of guessing the flag and the program accepting or rejecting it, you send your guess to the server (running the program) and if your input is correct it outputs the flag. The only practical difference here is that we need to generate the correct input locally and send the input to the server to receive the flag.

## Concept

This challenge is a bit different than other reversing challenges. Instead of guessing the flag and the program accepting or rejecting it, you send your guess to the server (running the program) and if your input is correct it outputs the flag. The only practical difference here is that we need to generate the correct input locally and send the input to the server to receive the flag.

## Objective

Reproduce the documented solution for Fuckzing reverse Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Binary Investigation

## Tools

python, file

## Phases

### analysis: Binary Investigation

As usual, we run file on the program to find what we are dealing with. $ file FUck_binary FUck_binary: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.6.32, BuildID[sha1]=583997ea22be0b90670780cb91b36de37e1100d2, not stripped START = 0x400B30 FIND = 0x403A40 AVOID = [0x403A7E + i * 60 for i in range(100)] p = angr.Project('FUck_binary') state = p.factory.blank_state(addr=START) return state.se.And(c = ' ') for i in

Documented artifact:
Throwing the binary into IDA, we are greeted with *this* graph view.

Ouch.

At the beginning of the program we are asked to input a team name:

Then, the program reads in 300 bytes of our input:

Following this, there are one hundred discrete checks on the user input. All the ones that I looked had did simple bitwise operations such as xor-ing, rolling, etc. For example, the following snippet checks the 0x30th character of the input (`buf[0x30] >> 1 & 256 == 0x21`).

If all of these checks pass, the server prints out the flag by calling the `get_flag` function from a shared library (this part is in the exact center of the graph view). Since we don't have access to this library, we are reliant on the server to receive the flag.

If any one of the checks fail, the execution diverges to the second half of the graph view, in a position corresponding to where it failed (i.e. if it failed the first check, it jumps to the first block in the second half). Finally, given

**Expected:** Next, we need to add constraints on stdin since we are reading from it for input. If we started execution later in the program, we would have had to constrain the memory where the input was read to. These constraints help to limit angr's search space and speed up solve time.
...
Now that we've constrained the input, we just need to create an execution path from our addresses and let angr run.
...
In around thirty seconds, angr was able to find a satisfying input.
...
Trimming the trailing null bytes, we find that the correct input is '@@@(h@@@@f@v@ @@/@vCo@&D@ACHP@@@@@@@@D@@ @X@@@@@B@h@]@@@W@UB@"(@Lq@@@@@,FBtH@?6@@" * k[Q@@@@@@@@@I@@'. When we send this to the server, it sends back 'Your flag is <REDACTED_FLAG>' with a string of random hex characters inside the braces that is different every time.

# Downloads
[FUck_binary](FUck_binary)  
[solve.py](solve.py)

## Source

- Repository: `pwning/public-writeup`
- Path: `ekoparty2016/rev250-fuckzing-reverse/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/ekoparty2016/rev250-fuckzing-reverse/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
