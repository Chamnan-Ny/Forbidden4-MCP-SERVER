---
id: challenge-void-execution-ef4439
name: Void Execution
description: > Source: https://www.ztz0.com/writeups/2025/tryhackme-hackfinity-battle/pwn/void-execution [Binary Exploitation](/writeups/2025/tryhackme-hackfinity-battle/pwn) # Void Execution PointsN/A SolvesN/A > No description. * * * Given a binary `voidexec` and `libc.so.6` file. int __fastcall main(int argc, const char **argv, const char **envp) { void *s; // [rsp+8h] [rbp-8h] setup(argc, argv, envp); s = mmap((void *)0xC0DE0000LL, 0x64uLL, 7, 34, -1, 0LL); memset(s, 0, 0x64uLL); puts("\nSend to void execution: "); read(0, s, 0x64uLL); puts("\nvoided!\n"); if ( (unsigned __int8)forbidden(s) ) exit(1); 
category: web
triggers: [void execution, web, void, execution]
tools: [curl]
artifacts: [.so]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-edb2daa99a1a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Void Execution

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-edb2daa99a1a.json` (`TECH-1519EB4E850ED09B`)
**Source validation:** `imported`

## When to use

- Void Execution
- web

## Steps

### 1. References

* [Shellcode Challenge 3](https://cov-comsec.github.io/posts/2021_assembly_and_shellcoding_walkthrough/#solution-shellcode-challenge-3) **Void Execution** Flag: **`<REDACTED_FLAG>`**

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
