# Modus Tollens

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14CABD8275151BB8`
> Repository: Dvd848/CTFs
> Original path: 2021_Matrix/Modus_Tollens.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Matrix/Modus_Tollens.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2021 Matrix
**Difficulty:** 

## Description

Remember your training, keep calm and carry on. A binary file was attached.

## Concept

Remember your training, keep calm and carry on. A binary file was attached.

## Objective

Reproduce the documented solution for Modus Tollens and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, ghidra, strace

## Phases

### exploitation: Solution

Let's run the attached binary: So we need to enter a flag. After checking if the flag is saved in plaintext as a string, and running strace in hope of some memcmp, we must open the program in a disassembler. Our main function looks like this: That looks horrible to reverse, we have no choice but to turn to black magic: angr. angr is a python framework for analyzing binaries. It combines both static and dynamic symbolic ("concolic") analysis, making it applicable to a variety of tasks. Using a si

```bash
root@kali:/media/sf_CTFs/matrix/Modus_Tollens# ./modus_tollens
Enter flag: test
Checking ...
Wrong! try again...
```

**Expected:** undefined8 main(void)

{
  size_t sVar1;
  ulong uVar2;
  long in_FS_OFFSET;
  undefined8 uStack160;
  byte user_input [128];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  uStack160 = 0x101309;
  printf("Enter flag: ");
  uStack160 = 0x101324;
  fgets((char *)user_input,128,stdin);
  uStack160 = 0x101333;
  sVar1 = strlen((char *)user_input);
  user_input[sVar1 - 1] = 0;
  uStack160 = 0x101350;
  printf("Checking ");
  uStack160 = 0x10135f;
  fflush(stdout);
  uStack160 = 0x101369;
  sleep(1);
  uStack160 = 0x101373;
  putchar(0x2e);
  uStack160 = 0x101382;
  fflush(stdout);
  uStack160 = 0x10138c;
  sleep(1);
  uStack160 = 0x101396;
  putchar(0x2e);
  uStack160 = 0x1013a5;
  fflush(stdout);
  uStack160 = 0x1013af;
  sleep(1);
  uStack160 = 0x1013bb;
  puts(".");
  uStack160 = 0x1013ca;
  fflush(stdout);
  uStack160 = 0x1013d4;
  sleep(1);
  uStack160 = 0x1013e7;
  uVar2 = f2(user_input[32],0xf);
  if ((int)uVar2 == 0) {
    uStack160 = 0x101402;
    uVar2 = f4(use

### exploitation: Solution (command 2)

Let's run the attached binary: So we need to enter a flag. After checking if the flag is saved in plaintext as a string, and running strace in hope of some memcmp, we must open the program in a disassembler. Our main function looks like this: That looks horrible to reverse, we have no choice but to turn to black magic: angr. angr is a python framework for analyzing binaries. It combines both static and dynamic symbolic ("concolic") analysis, making it applicable to a variety of tasks. Using a si

```python
import sys
import angr
import claripy

FLAG_LEN = 44

base_addr = 0x100000 # To match addresses to Ghidra

proj = angr.Project("./modus_tollens", main_opts={'base_addr': base_addr}) 

flag_chars = [claripy.BVS('flag_%d' % i, 8) for i in range(FLAG_LEN)]
flag = claripy.Concat( *flag_chars + [claripy.BVV(b'\n')]) # Add \n for fgets() to accept the input

state = proj.factory.full_init_state(
        args=['./modus_tollens'],
        add_options=angr.options.unicorn,
        stdin=flag,
)

# Add constraints that all characters are printable
for k in flag_chars:
    state.solver.add(k >= ord('!'))
    state.solver.add(k <= ord('~'))

simgr = proj.factory.simulation_manager(state)
simgr.explore(
    find  = lambda st: b'Sucess!' in st.posix.dumps(sys.stdout.fileno()),
    avoid = lambda st: b'Wrong!'  in st.posix.dumps(sys.stdout.fileno())
)

for found in simgr.found:
    print(found.posix.dumps(sys.stdin.fileno()).decode("ascii"))
```

**Expected:** undefined8 main(void)

{
  size_t sVar1;
  ulong uVar2;
  long in_FS_OFFSET;
  undefined8 uStack160;
  byte user_input [128];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  uStack160 = 0x101309;
  printf("Enter flag: ");
  uStack160 = 0x101324;
  fgets((char *)user_input,128,stdin);
  uStack160 = 0x101333;
  sVar1 = strlen((char *)user_input);
  user_input[sVar1 - 1] = 0;
  uStack160 = 0x101350;
  printf("Checking ");
  uStack160 = 0x10135f;
  fflush(stdout);
  uStack160 = 0x101369;
  sleep(1);
  uStack160 = 0x101373;
  putchar(0x2e);
  uStack160 = 0x101382;
  fflush(stdout);
  uStack160 = 0x10138c;
  sleep(1);
  uStack160 = 0x101396;
  putchar(0x2e);
  uStack160 = 0x1013a5;
  fflush(stdout);
  uStack160 = 0x1013af;
  sleep(1);
  uStack160 = 0x1013bb;
  puts(".");
  uStack160 = 0x1013ca;
  fflush(stdout);
  uStack160 = 0x1013d4;
  sleep(1);
  uStack160 = 0x1013e7;
  uVar2 = f2(user_input[32],0xf);
  if ((int)uVar2 == 0) {
    uStack160 = 0x101402;
    uVar2 = f4(use

### exploitation: Solution (command 3)

Let's run the attached binary: So we need to enter a flag. After checking if the flag is saved in plaintext as a string, and running strace in hope of some memcmp, we must open the program in a disassembler. Our main function looks like this: That looks horrible to reverse, we have no choice but to turn to black magic: angr. angr is a python framework for analyzing binaries. It combines both static and dynamic symbolic ("concolic") analysis, making it applicable to a variety of tasks. Using a si

```bash
root@kali:/media/sf_CTFs/matrix/Modus_Tollens# source ~/.virtualenvs/angr/bin/activate
(angr) root@kali:/media/sf_CTFs/matrix/Modus_Tollens# python3 angr.py
WARNING | 2021-02-27 22:21:22,373 | angr.simos.simos | stdin is constrained to 45 bytes (has_end=True). If you are only providing the first 45 bytes instead of the entire stdin, please use stdin=SimFileStream(name='stdin', content=your_first_n_bytes, has_end=False).
WARNING | 2021-02-27 22:21:22,445 | angr.exploration_techniques.explorer | Using unicorn with find/avoid conditions that are a lambda (not a number, set, tuple or list)
WARNING | 2021-02-27 22:21:22,445 | angr.exploration_techniques.explorer | Unicorn may step over states that match the condition (find or avoid) without stopping.
<REDACTED_FLAG>

(angr) root@kali:/media/sf_CTFs/matrix/Modus_Tollens# deactivate
```

**Expected:** undefined8 main(void)

{
  size_t sVar1;
  ulong uVar2;
  long in_FS_OFFSET;
  undefined8 uStack160;
  byte user_input [128];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  uStack160 = 0x101309;
  printf("Enter flag: ");
  uStack160 = 0x101324;
  fgets((char *)user_input,128,stdin);
  uStack160 = 0x101333;
  sVar1 = strlen((char *)user_input);
  user_input[sVar1 - 1] = 0;
  uStack160 = 0x101350;
  printf("Checking ");
  uStack160 = 0x10135f;
  fflush(stdout);
  uStack160 = 0x101369;
  sleep(1);
  uStack160 = 0x101373;
  putchar(0x2e);
  uStack160 = 0x101382;
  fflush(stdout);
  uStack160 = 0x10138c;
  sleep(1);
  uStack160 = 0x101396;
  putchar(0x2e);
  uStack160 = 0x1013a5;
  fflush(stdout);
  uStack160 = 0x1013af;
  sleep(1);
  uStack160 = 0x1013bb;
  puts(".");
  uStack160 = 0x1013ca;
  fflush(stdout);
  uStack160 = 0x1013d4;
  sleep(1);
  uStack160 = 0x1013e7;
  uVar2 = f2(user_input[32],0xf);
  if ((int)uVar2 == 0) {
    uStack160 = 0x101402;
    uVar2 = f4(use

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Matrix/Modus_Tollens.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Matrix/Modus_Tollens.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
