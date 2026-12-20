# Google CTF 2023 - pwn: Wat the WASM writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7442B8937694EDE8`
> Repository: google/google-ctf
> Original path: 2023/quals/pwn-watthewasm/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/pwn-watthewasm/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2023
**Difficulty:** 

## Description

As mentioned before, Liftoff is one of the Wasm compilers in v8. In particular, it's the baseline compiler that gets executed the first time you instantiate a module and run a function inside. So what's the CacheState in Liftoff? Wasm is a stack-based machine. Check out this example in wat format: It first pushes two constants onto the value stack and the i32.add instruction will pop two values add them and push the result back. In the Liftoff compiler, we translate this to x64 machine code and we obviously want to use the CPU registers to store these values. That means we need to keep track which Wasm value is mapped to which CPU register. And since we have a limited number of registers, we

## Concept

As mentioned before, Liftoff is one of the Wasm compilers in v8. In particular, it's the baseline compiler that gets executed the first time you instantiate a module and run a function inside. So what's the CacheState in Liftoff? Wasm is a stack-based machine. Check out this example in wat format: It first pushes two constants onto the value stack and the i32.add instruction will pop two values add them and push the result back. In the Liftoff compiler, we translate this to x64 machine code and we obviously want to use the CPU registers to store these values. That means we need to keep track which Wasm value is mapped to which CPU register. And since we have a limited number of registers, we

## Objective

Reproduce the documented solution for Google CTF 2023 - pwn: Wat the WASM writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Liftoff
- Exploitation

## Tools

git

## Phases

### analysis: Liftoff

As mentioned before, Liftoff is one of the Wasm compilers in v8. In particular, it's the baseline compiler that gets executed the first time you instantiate a module and run a function inside. So what's the CacheState in Liftoff? Wasm is a stack-based machine. Check out this example in wat format: It first pushes two constants onto the value stack and the i32.add instruction will pop two values add them and push the result back. In the Liftoff compiler, we translate this to x64 machine code and

**Expected:** i32.const 0x1300
i32.const 0x37
i32.add

### exploitation: Exploitation

We can turn this behavior into an info leak easily: This TierupCheck is only executed if the branch is taken. Since we're not taking it, we'll never acquire the temporary registers which might spill an existing register to the stack. However, even if we didn't execute the code, the CacheState was updated by the compiler to say that another register has been spilled. Now reading the associated value will read uninitialized memory from the machine stack. Now for memory corruption we can use the se

Documented artifact:
(loop $my_loop
    i32.const 0
    br_if $my_loop
  )

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/pwn-watthewasm/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/pwn-watthewasm/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
