---
id: challenge-the-art-of-software-security-assessment-6e4d70
name: The Art of Software Security Assessment
description: [ ] Part 1: Introduction to Software Security Assessment [x] Chapter 1: Software Vulnerability Fundamentals [ ] Chapter 2: Design Review [ ] Part 2: Software Vulnerabilities [ ] Memory Corruption [ ] Part 3: Software Vulnerabilities in Practice
category: pwn
triggers: [the art of software security assessment, buffer_overflow, unknown, art, software, security, assessment]
tools: [john]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-9046d35f88a7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# The Art of Software Security Assessment

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-9046d35f88a7.json` (`TECH-BD114F89415D12D4`)
**Source validation:** `imported`

## When to use

- The Art of Software Security Assessment
- buffer_overflow
- Unknown

## Steps

### 1. Buffer Overflows

Buffer overflow is a software bug in which data copied to a location in memory exceeds the size of the reserved destination area. Stack overflows Stack overflows are buffer overflows in which the target buffer is located on the runtime program stack. Note: Usually, functions are called before main() to set up the environment for the process. For example, glibc Linux systems usually begin with a function named _start(), which calls _libc_start_main(), which in turn calls main(). Local variables n Documented artifact: +--------------------------------------------------+ _ .---| pointer to previous _EXCEPTION_REGISTRATION | | | +--------------------------------------------------+ | | | SEH handler #3 | | | +--------------------------------------------------+ | current stack frame | | | | | +--------------------------------------------------+ | | | | | | +--------------------------------------------------+ ^ `-> | pointer to previous _EXCEPTION_REGISTRATION |---. +-------------------------

**Expected:** mov edi,edi ; placeholder added to ease runtime patching for system monitoring and debugging push ebp mov ebp,esp

### 2. Off-by-One Errors

strlen() counts everything apart from \0. OSes running on Intel x86 machines are off-by-one exploitable. You can overwrite the least significant byte of the saved frame pointer. If the overwritten base pointer points to user-controllable data, program is pwned. Off-by-one can also overwrite adjacent variables. Documented artifact: int get\_user(char \*user) { char buf[1024]; if(strlen(user) > sizeof(buf)) die("error: user string too long\n"); strcpy(buf, user); ... }

### 3. Heap Overflows

malloc() memory is fetched and returned to the user. free() memory is deallocated => the system must mark it as free. This state information is stored inline, a block is returned to the user. Block Size of current block Size of previous block Whether the block is free or in use Some additional flags Standard attack technique: 1. Free blocks have pointers to next and previous blocks in the free chunks list. 2. When a block is freed, it is coalesced with adjacent blocks. 3. Merge: removes next chu Documented artifact: int unlink(ListElement *element) { ListElement *next = element->next; ListElement *prev = element->prev; next->prev = prev; prev->next = next; return 0; }

**Expected:** returned to the user.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
