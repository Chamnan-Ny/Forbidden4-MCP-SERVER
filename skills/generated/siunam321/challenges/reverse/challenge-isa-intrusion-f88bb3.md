---
id: challenge-isa-intrusion-f88bb3
name: ISA Intrusion
description: 91 solves / 200 points Author: harrier Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: reverse
triggers: [isa intrusion, dynamic_analysis, hkcert ctf 2023, isa, intrusion]
tools: [python, gdb, radare2]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-6f27506aad1a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ISA Intrusion

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-6f27506aad1a.json` (`TECH-9C7EF3FE013EF075`)
**Source validation:** `imported`

## When to use

- ISA Intrusion
- dynamic_analysis
- HKCERT CTF 2023

## Steps

### 1. What Is This Challenge?

In this challenge, we can go to a web application: We can click the "Load" button to load the custom assembly language that written by Black Bauhinia: Then, we can click the "Run" button to run the assembly code: In this challenge, we can also read the documentation of the Bauhinia ISA custom assembly language: https://hackmd.io/@blackb6a/hkcert-ctf-2023-i-en-a58d115f39feab46. So, there're tons of stuff we need to digest in the documentation, and I'll try to summarize it: Bauhinia ISA is a custo

**Expected:** mnemonic argument1, argument2 ... JMP 0x400000

### 2. Dynamic Reverse Engineering

Armed with the above information, we can finally tinker with the challenge's assembly code! In the web application, we can choose the "Debug Playground" to debug the assembly code: Let's copy the challenge's assembly code to there! In the "Debug Playground", we can view the stack and memory. (it's like gdb but more user-friendly) When we run it, it returned exit code 65 (STEP COUNT EXCEEDED). To find out why this is happening, we can set a breakpoint at line 1 by clicking line 1: Then run it aga

```python
R1 = 0
while R1 < 100000:
    R1 += 1
```

**Expected:** ADD R1, 1; LT R1, 100000; JNZ -35; ... ADD R1, 1; LT R1, 0; JNZ -35;

### 3. Dynamic Reverse Engineering (command 2)

Armed with the above information, we can finally tinker with the challenge's assembly code! In the web application, we can choose the "Debug Playground" to debug the assembly code: Let's copy the challenge's assembly code to there! In the "Debug Playground", we can view the stack and memory. (it's like gdb but more user-friendly) When we run it, it returned exit code 65 (STEP COUNT EXCEEDED). To find out why this is happening, we can set a breakpoint at line 1 by clicking line 1: Then run it aga

```python
R1 = 0
while R1 < 0:
    R1 += 1
```

**Expected:** ADD R1, 1; LT R1, 100000; JNZ -35; ... ADD R1, 1; LT R1, 0; JNZ -35;

### 4. Dynamic Reverse Engineering (command 3)

Armed with the above information, we can finally tinker with the challenge's assembly code! In the web application, we can choose the "Debug Playground" to debug the assembly code: Let's copy the challenge's assembly code to there! In the "Debug Playground", we can view the stack and memory. (it's like gdb but more user-friendly) When we run it, it returned exit code 65 (STEP COUNT EXCEEDED). To find out why this is happening, we can set a breakpoint at line 1 by clicking line 1: Then run it aga Documented artifact: ffffff88 686b636572743233 hkcert23 ffffff90 7b73306d3374316d {s0m3t1m ffffff98 335f6937735f6534 3_i7s_e4 ffffffa0 736933725f37305f si3r_70_ ffffffa8 64796e346d31635f dyn4m1c_ ffffffb0 7233765f6a753574 r3v_ju5t ffffffb8 5f7034746368266c _p4tch&l ffffffc0 306f6b5f34745f6d 0ok_4t_m ffffffc8 336d6f72797d0000 3mory}

**Expected:** ADD R1, 1; LT R1, 100000; JNZ -35; ... ADD R1, 1; LT R1, 0; JNZ -35;

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
