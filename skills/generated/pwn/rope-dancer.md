---
id: rope-dancer
name: Rope Dancer
description: A circus has just opened near you and you would love to work there as a rope dancer. Perhaps you could access their recruitment criteria to maximize your chances of being selected? Format : <REDACTED_FLAG> Author : SoEasY
category: pwn
triggers: [rope dancer, buffer_overflow, heroctf v 5, rope, dancer]
tools: [python, pwntools, checksec, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: heroctf-heroctf-v5-061d0ecee72a
source_type: technique
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Rope Dancer

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `heroctf-heroctf-v5-061d0ecee72a.json` (`TECH-7255C67769C57F07`)
**Source validation:** `imported`

## When to use

- Rope Dancer
- buffer_overflow
- HeroCTF V 5

## Steps

### 1. Write Up

First of all, let's take some informations about the binary: So we have an x64 ELF, and the checksec output is typicall of hand-written assembly challenges, only using syscalls. Let's launch the binary. Alright, we are asked for 3 inputs: a "yes/no", an email and a motivation letter. Let's look at the code in IDA. Let's look at the function get_motivation_letter(): We can here notice a buffer overflow in the email stach buffer. By the way, we can also see a buffer overflow in the bss buffer moti

```bash
file ropedancer
ropedancer: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, not stripped

checksec ./ropedancer
[*] '/home/soeasy/GitHub/HeroCTF_v5/Pwn/Rope_Dancer/ropedancer'
    Arch:     amd64-64-little
    RELRO:    No RELRO
    Stack:    No canary found
    NX:       NX disabled
    PIE:      No PIE (0x400000)
    RWX:      Has RWX segments
```

**Expected:** output is typicall of hand-written assembly challenges, only using syscalls.

### 2. Write Up (command 2)

First of all, let's take some informations about the binary: So we have an x64 ELF, and the checksec output is typicall of hand-written assembly challenges, only using syscalls. Let's launch the binary. Alright, we are asked for 3 inputs: a "yes/no", an email and a motivation letter. Let's look at the code in IDA. Let's look at the function get_motivation_letter(): We can here notice a buffer overflow in the email stach buffer. By the way, we can also see a buffer overflow in the bss buffer moti

```bash
./ropedancer
Hello. So, you want to be a ROPedancer? A
Well, let me know if you change your mind.

./ropedancer
Hello. So, you want to be a ROPedancer? yes
Alright. Please enter an email on which we can contact you: okokookok
This is not a valid email, don't waste my time.

./ropedancer
Hello. So, you want to be a ROPedancer? yes
Alright. Please enter an email on which we can contact you: ok@gmail.com
Thanks. You have 400 characters to convince me to hire you: zjdpizjdpijzdipjapidjza
We will get back to you soon. Good bye.
```

**Expected:** output is typicall of hand-written assembly challenges, only using syscalls.

### 3. Write Up (command 3)

First of all, let's take some informations about the binary: So we have an x64 ELF, and the checksec output is typicall of hand-written assembly challenges, only using syscalls. Let's launch the binary. Alright, we are asked for 3 inputs: a "yes/no", an email and a motivation letter. Let's look at the code in IDA. Let's look at the function get_motivation_letter(): We can here notice a buffer overflow in the email stach buffer. By the way, we can also see a buffer overflow in the bss buffer moti

```bash
void __noreturn start()
{
  signed __int64 v0; // rax
  signed __int64 v1; // rax
  signed __int64 v2; // rax
  signed __int64 v3; // rax
  int buffer_yes_no; // [rsp+0h] [rbp-4h] BYREF

  v0 = sys_write(1u, "Hello. So, you want to be a ROPedancer? ", 0x29uLL);
  v1 = sys_read(0, (char *)&buffer_yes_no, 4uLL);
  if ( buffer_yes_no == '\nsey' )
  {
    v2 = sys_write(1u, "Alright. Please enter an email on which we can contact you: ", 0x3DuLL);
    get_motivation_letter();
  }
  else
  {
    v3 = sys_write(1u, "Well, let me know if you change your mind.\n", 0x2CuLL);
  }
  exit(1);
}
```

**Expected:** output is typicall of hand-written assembly challenges, only using syscalls.

## Placeholders to review

`LSB`, `SYSV`, `RELRO`, `PIE`, `RWX`, `BYREF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
