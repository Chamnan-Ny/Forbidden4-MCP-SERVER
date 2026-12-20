# ISA Intrusion

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C7EF3FE013EF075`
> Repository: siunam321/CTF-Writeups
> Original path: HKCERT-CTF-2023/reverse/ISA-Intrusion/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2023/reverse/ISA-Intrusion/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** HKCERT CTF 2023
**Difficulty:** 

## Description

91 solves / 200 points Author: harrier Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

91 solves / 200 points Author: harrier Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for ISA Intrusion and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What Is This Challenge?
- Dynamic Reverse Engineering
- Dynamic Reverse Engineering (command 2)
- Dynamic Reverse Engineering (command 3)

## Tools

python, gdb, radare2

## Phases

### analysis: What Is This Challenge?

In this challenge, we can go to a web application: We can click the "Load" button to load the custom assembly language that written by Black Bauhinia: Then, we can click the "Run" button to run the assembly code: In this challenge, we can also read the documentation of the Bauhinia ISA custom assembly language: https://hackmd.io/@blackb6a/hkcert-ctf-2023-i-en-a58d115f39feab46. So, there're tons of stuff we need to digest in the documentation, and I'll try to summarize it: Bauhinia ISA is a custo

**Expected:** mnemonic argument1, argument2
...
JMP 0x400000

### analysis: Dynamic Reverse Engineering

Armed with the above information, we can finally tinker with the challenge's assembly code! In the web application, we can choose the "Debug Playground" to debug the assembly code: Let's copy the challenge's assembly code to there! In the "Debug Playground", we can view the stack and memory. (it's like gdb but more user-friendly) When we run it, it returned exit code 65 (STEP COUNT EXCEEDED). To find out why this is happening, we can set a breakpoint at line 1 by clicking line 1: Then run it aga

```python
R1 = 0
while R1 < 100000:
    R1 += 1
```

**Expected:** ADD R1, 1;
LT R1, 100000;
JNZ -35;
...
ADD R1, 1;
LT R1, 0;
JNZ -35;

### analysis: Dynamic Reverse Engineering (command 2)

Armed with the above information, we can finally tinker with the challenge's assembly code! In the web application, we can choose the "Debug Playground" to debug the assembly code: Let's copy the challenge's assembly code to there! In the "Debug Playground", we can view the stack and memory. (it's like gdb but more user-friendly) When we run it, it returned exit code 65 (STEP COUNT EXCEEDED). To find out why this is happening, we can set a breakpoint at line 1 by clicking line 1: Then run it aga

```python
R1 = 0
while R1 < 0:
    R1 += 1
```

**Expected:** ADD R1, 1;
LT R1, 100000;
JNZ -35;
...
ADD R1, 1;
LT R1, 0;
JNZ -35;

### analysis: Dynamic Reverse Engineering (command 3)

Armed with the above information, we can finally tinker with the challenge's assembly code! In the web application, we can choose the "Debug Playground" to debug the assembly code: Let's copy the challenge's assembly code to there! In the "Debug Playground", we can view the stack and memory. (it's like gdb but more user-friendly) When we run it, it returned exit code 65 (STEP COUNT EXCEEDED). To find out why this is happening, we can set a breakpoint at line 1 by clicking line 1: Then run it aga

Documented artifact:
ffffff88 686b636572743233 hkcert23
ffffff90 7b73306d3374316d {s0m3t1m
ffffff98 335f6937735f6534 3_i7s_e4
ffffffa0 736933725f37305f si3r_70_
ffffffa8 64796e346d31635f dyn4m1c_
ffffffb0 7233765f6a753574 r3v_ju5t
ffffffb8 5f7034746368266c _p4tch&l
ffffffc0 306f6b5f34745f6d 0ok_4t_m
ffffffc8 336d6f72797d0000 3mory}

**Expected:** ADD R1, 1;
LT R1, 100000;
JNZ -35;
...
ADD R1, 1;
LT R1, 0;
JNZ -35;

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HKCERT-CTF-2023/reverse/ISA-Intrusion/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2023/reverse/ISA-Intrusion/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
