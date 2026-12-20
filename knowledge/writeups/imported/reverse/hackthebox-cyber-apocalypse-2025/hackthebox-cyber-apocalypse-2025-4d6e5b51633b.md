# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96A6756115DB460C`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: reversing/[Easy] EndlessCycle/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Easy]%20EndlessCycle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

EndlessCycle 14th February 2025 Prepared By: clubby789 Challenge Author: clubby789 Difficulty: Easy

## Concept

EndlessCycle 14th February 2025 Prepared By: clubby789 Challenge Author: clubby789 Difficulty: Easy

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Using a decompiler
- Dumping self-modifying code with a debugger

## Phases

### analysis: Decompilation

The binary is stripped, but small. We begin by allocating some memory with PROT_READ|PROT_WRITE|PROT_EXEC permissions. We then seed rand with some global variable. We then iterate over a series of numbers. For each, we call rand() that many times, advancing the internal state of the RNG. We then finally call rand() once more and store the least significant byte in the code array. This seems to be constructing some machine code function by advancing rand by specific amounts and taking the result.

```c
int32_t main(int32_t argc, char** argv, char** envp)
  uint8_t* code = mmap(addr: nullptr, len: 0x9e, prot: 7, flags: 0x21, fd: 0xffffffff, offset: 0)
  srand(x: number)
  
  for (uint64_t i = 0; i u<= 0x9d; i += 1)
      for (uint64_t j = 0; j u< sx.q(numbers[i]); j += 1)
          rand()
      
      code[i] = rand() & 0xff
  
  if (code() != 1)
      puts(str: "The mysteries of the universe remain closed to you...")
  else
      puts(str: "You catch a brief glimpse of the Dragon's Heart - the truth has …")
  
  return 0
```

### analysis: Debugging

First, we'll place a breakpoint at mmap and then call finish so we know where the code is allocated. We'll use hbreak *$rax to brake at the entry point of the allocated code. Note that we use a hardware breakpoint - normal breakpoints work by writing a trap instruction (0xcc) into the code, which would be later overwritten by the generated code. Once we hit the breakpoint, we'll use dump memory /tmp/out $rip $rip+0x1000 to dump it out, then open up the produced code in a decompiler. We begin by

```c
int64_t _start()
  int64_t var_10 = 0x101213e
  int64_t prompt
  __builtin_strncpy(dest: &prompt, src: "What is the flag? ", n: 0x14)
  syscall(sys_write {1}, fd: 1, buf: &prompt, count: 0x12)
  void buffer
  int64_t result = syscall(sys_read {0}, fd: 0, buf: &buffer, count: 0x100)
  
  if (result s<= 0)
      return result
```

**Expected:** return 1.

### analysis: Debugging (command 2)

First, we'll place a breakpoint at mmap and then call finish so we know where the code is allocated. We'll use hbreak *$rax to brake at the entry point of the allocated code. Note that we use a hardware breakpoint - normal breakpoints work by writing a trap instruction (0xcc) into the code, which would be later overwritten by the generated code. Once we hit the breakpoint, we'll use dump memory /tmp/out $rip $rip+0x1000 to dump it out, then open up the produced code in a decompiler. We begin by

```c
int32_t* i = &buffer
  bool is_ok
  
  do
      *i ^= 0xbeefcafe
      i = &i[1]
  while (i u< 0x1a + &buffer)
```

**Expected:** return 1.

### analysis: Debugging (command 3)

First, we'll place a breakpoint at mmap and then call finish so we know where the code is allocated. We'll use hbreak *$rax to brake at the entry point of the allocated code. Note that we use a hardware breakpoint - normal breakpoints work by writing a trap instruction (0xcc) into the code, which would be later overwritten by the generated code. Once we hit the breakpoint, we'll use dump memory /tmp/out $rip $rip+0x1000 to dump it out, then open up the produced code in a decompiler. We begin by

```c
char* bufptr = &buffer
  uint8_t* dataptr = &data_84
  int64_t i_1 = 0x1a
  
  while (i_1 != 0)
      uint8_t dataval = *dataptr
      char bufval = *bufptr
      is_ok = dataval == bufval
      dataptr = &dataptr[1]
      bufptr = &bufptr[1]
      i_1 -= 1
      
      if (dataval != bufval)
          break
  
  return zx.q(is_ok)
```

**Expected:** return 1.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `reversing/[Easy] EndlessCycle/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Easy]%20EndlessCycle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
