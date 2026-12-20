# LattiaVM

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F9061BE192862AA4`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: pwn/lattia-vm-1/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/lattia-vm-1/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

Some dude's been hyping up his all-new, totally one-of-a-kind project that's apparently coming soon. Fortunately, someone found an early-access port to one of his devices. It leads to a custom stack-based VM sandbox. Maybe we can leave him a surprise message there.

## Concept

Some dude's been hyping up his all-new, totally one-of-a-kind project that's apparently coming soon. Fortunately, someone found an early-access port to one of his devices. It leads to a custom stack-based VM sandbox. Maybe we can leave him a surprise message there.

## Objective

Reproduce the documented solution for LattiaVM and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Uninitialized Blob of Data: `var_418
- The Uninitialized Blob of Data: `var_418` (command 2)
- The Uninitialized Blob of Data: `var_418` (command 3)
- The Interpreter: `sub_401493

## Tools

python, pwntools, gdb, checksec, strings, file, ghidra, docker

## Phases

### analysis: The Uninitialized Blob of Data: `var_418`

The rest of main is equally boring, besides this function: This is where the real work happens. It seems to take in an unknown argument in main's stack frame labeled var_418. I'll just open the Stack panel of BinaryNinja and take a quick peek aaaand that's pretty big: that's... hold on let me pull up a calc[1] [1] "calc" is short for "calculator". This footnote may be of use to the uninitiated. That's at most 1028 bytes of uninitialized data placed right on the stack, and it's being passed strai

```c
00401290        void var_418; // decompiler artifact, this line can be ignored
00401290        sub_401493(&var_418, &decodedBytes, (int64_t)(int32_t)(inputLen >> 1));
```

### analysis: The Uninitialized Blob of Data: `var_418` (command 2)

The rest of main is equally boring, besides this function: This is where the real work happens. It seems to take in an unknown argument in main's stack frame labeled var_418. I'll just open the Stack panel of BinaryNinja and take a quick peek aaaand that's pretty big: that's... hold on let me pull up a calc[1] [1] "calc" is short for "calculator". This footnote may be of use to the uninitiated. That's at most 1028 bytes of uninitialized data placed right on the stack, and it's being passed strai

```c
entry-0x418  void var_418
entry-0x418  ?? ?? ?? ?? ?? ?? ?? ??
entry-0x410  ?? ?? ?? ?? ?? ?? ?? ??
// (123 lines omitted)
entry -0x28  ?? ?? ?? ?? ?? ?? ?? ??
entry -0x20  ?? ?? ?? ?? ?? ?? ?? ??
entry -0x18  ?? ?? ?? ??
entry -0x14  uint32_t var_14
entry -0x10  int64_t var_10
entry  -0x8  int64_t __saved_rbp
entry        void* const __return_addr
```

### analysis: The Uninitialized Blob of Data: `var_418` (command 3)

The rest of main is equally boring, besides this function: This is where the real work happens. It seems to take in an unknown argument in main's stack frame labeled var_418. I'll just open the Stack panel of BinaryNinja and take a quick peek aaaand that's pretty big: that's... hold on let me pull up a calc[1] [1] "calc" is short for "calculator". This footnote may be of use to the uninitiated. That's at most 1028 bytes of uninitialized data placed right on the stack, and it's being passed strai

Documented artifact:
0x418 (start of ?? bytes)
- 0x14 (start of non-?? bytes)
 =====
 0x404 = 1028 in decimal, or 1024 + 4

### analysis: The Interpreter: `sub_401493`

Let's see how sub_401493 handles these arguments. Let's give them names based on the invocation: And here's the decompiled code: Alright, rename time: var_7c -> instructionPtr var_78 -> iterCount rax_7 -> opcode And now, let's go through the switch cases.

```c
sub_401493(
    &var_418,      // data
    &decodedBytes, // bytecode
    (int64_t)(int32_t)(inputLen >> 1) // bytecodeLen
);
```

### analysis: The Interpreter: `sub_401493` (command 2)

Let's see how sub_401493 handles these arguments. Let's give them names based on the invocation: And here's the decompiled code: Alright, rename time: var_7c -> instructionPtr var_78 -> iterCount rax_7 -> opcode And now, let's go through the switch cases.

```c
00401493    int64_t sub_401493(void* data, uint8_t* bytecode, int64_t bytecodeLen)

00401493    {
                // sets the last 4 bytes to 0
                // so far, leaves the other 1024 bytes uninitialized
00401493        *(uint32_t*)((char*)data + 0x400) = 0;
004014c4        int32_t var_7c = 0;
004014d2        int32_t var_78 = 0;
004014d2
                // loops
00401984        while (true)
00401984        {
                    // exit condition #1. based on the error message,
                    // var_78 is the "iteration counter".
                    // it must not exceed 512 or else it stops your program.
                    // this is literally 1984. or, well, address 00401984, i guess.
00401984            if (var_78 >= 0x200)
00401984            {
0040199e                printf(
0040199e                    "\x1b[0;31mError: Program took more than %d iterations.\x1b[0;37m\n",
0040199e                    0x200);
004019a8                exit(1);
004019a8                /* no return */
00401984            }
00401984
                    // exit condition #2.
                    // var_7c is the "instruction pointer".
                    // it must remain within [0, bytecodeLen).
                    // it's used to index into the bytecode.
004014f0            if (var_7c = bytecodeLen)
004014f0            {
004014fc                puts("\x1b[0;31mError: Instruction pointer went out of bounds.\x1b[0;37m");
00401506                exit(1);
00401506                /* no return */
004014f0            }
004014f0
                    // rax_7 here is declared as a u32, but it's just widened.
                    // it only contains exactly 1 byte from the `bytecode`: the one at the instruction pointer.
0040151e            uint32_t rax_7 = (uint32_t)bytecode[(int64_t)var_7c];
0040151e
                    // exit condition #3. this is the default branch of the switch/case.
00401528            if (rax_7 > 0xd)
00401528            {
00401960                printf("\x1b[0;31mError: Unrecognized instruction at PC %d\x1b[0;37m\n",
00401960                    (uint64_t)var_7c);
0040196a                exit(1);
0040196a                /* no return */
00401528            }
00401528
                    // executing the current instruction
00401528            switch (rax_7)
00401528            {
00401551-0040154f       // NOTE: cases from 0 to 0xd omitted.
                        // the default case was exit condition #3.
00401528            }
00401528
                    // increment instruction pointer and iteration count.
00401976            var_7c += 1;
0040197a            var_78 += 1;
00401984        }
00401984
                // tells us our iteration count at the end.
00401945        return printf("Program finished. Took %d iterations.\n", (uint64_t)var_78,
00401945            &jump_table_4022bc);
```

### analysis: Opcode 0x00: PUSH and `push()`

This opcode reads a 2nd byte from the bytecode. This means it takes an argument, and the full command would be 00xx. It passes both data (which is still behind a pointer) and the opcode's argument xx into sub_4013f6. Let's see that function. Inside we see a lot of typecasts for data, which all seem to lead to uint32_t* and an immediate dereference: This was also true in the start of our parent function: This suggests that data is an array of 32-bit integers. Let's assume they're unsigned. From h

```c
00401528            switch (opcode)
00401528            {
00401551                case 0:
00401551                {
00401551                    instructionPtr += 1;
0040157d                    sub_4013f6(data, (uint32_t)bytecode[(int64_t)instructionPtr]);
00401551                    break;
00401551                }
00401596-0040154f       // 
00401528            }
```

**Expected:** we see a lot of typecasts for data, which all seem to lead to uint32_t* and an immediate dereference: This was also true in the start of our parent function: This suggests that data is an array of 32-bit integers.

### analysis: Opcode 0x00: PUSH and `push()` (command 2)

This opcode reads a 2nd byte from the bytecode. This means it takes an argument, and the full command would be 00xx. It passes both data (which is still behind a pointer) and the opcode's argument xx into sub_4013f6. Let's see that function. Inside we see a lot of typecasts for data, which all seem to lead to uint32_t* and an immediate dereference: This was also true in the start of our parent function: This suggests that data is an array of 32-bit integers. Let's assume they're unsigned. From h

```c
004013f6    int64_t sub_4013f6(void* data, int32_t arg2)

004013f6    {
            //  v vvvvvvvvv         vvvv             v vvvvvvvvv         vvvv
004013f6        *(uint32_t*)((char*)data + ((int64_t)*(uint32_t*)((char*)data + 0x400) << 2)) =
004013f6            arg2;
            //                   v vvvvvvvvv         vvvv
0040141c        int32_t result = *(uint32_t*)((char*)data + 0x400);
            //  v vvvvvvvvv         vvvv
00401429        *(uint32_t*)((char*)data + 0x400) = result + 1;
00401430        return result;
004013f6    }
```

**Expected:** we see a lot of typecasts for data, which all seem to lead to uint32_t* and an immediate dereference: This was also true in the start of our parent function: This suggests that data is an array of 32-bit integers.

### analysis: Opcode 0x00: PUSH and `push()` (command 3)

This opcode reads a 2nd byte from the bytecode. This means it takes an argument, and the full command would be 00xx. It passes both data (which is still behind a pointer) and the opcode's argument xx into sub_4013f6. Let's see that function. Inside we see a lot of typecasts for data, which all seem to lead to uint32_t* and an immediate dereference: This was also true in the start of our parent function: This suggests that data is an array of 32-bit integers. Let's assume they're unsigned. From h

```c
00401493    int64_t sub_401493(int32_t* data, uint8_t* bytecode, int64_t bytecodeLen)

00401493    {
                // sets the last 4 bytes (the last u32) to 0
                // so far, leaves the other 1024 bytes (enough to fit 256 more of u32) uninitialized
00401493        *(uint32_t*)((char*)data + 0x400) = 0;
```

**Expected:** we see a lot of typecasts for data, which all seem to lead to uint32_t* and an immediate dereference: This was also true in the start of our parent function: This suggests that data is an array of 32-bit integers.

### analysis: Opcode 0x01: POP and `pop()`

Moving on, let's check the next case: Just one function call. It has a return value, but it's immediately discarded by our opcode. Simple enough to guess its name: It does a bounds check this time, but only downwards. If we're already above the stack, it still functions as normal. In both push and pop, the value at data[0x100] is used to track the number of elements in the stack. If the stack looked like [5, 8, 13], the value of data[0x100] would be 3. If we then execute the opcode 01, the stack

```c
00401596                case 1:
00401596                {
00401596                    int32_t var_10_1 = sub_401431(data);
00401596                    break;
00401596                }
```

**Expected:** return value, but it's immediately discarded by our opcode.

### analysis: Opcode 0x01: POP and `pop()` (command 2)

Moving on, let's check the next case: Just one function call. It has a return value, but it's immediately discarded by our opcode. Simple enough to guess its name: It does a bounds check this time, but only downwards. If we're already above the stack, it still functions as normal. In both push and pop, the value at data[0x100] is used to track the number of elements in the stack. If the stack looked like [5, 8, 13], the value of data[0x100] would be 3. If we then execute the opcode 01, the stack

```c
00401431    uint64_t pop(uint32_t* data)

00401431    {
00401431        if (data[0x100] > 0)
00401449        {
00401482            data[0x100] -= 1;
00401492            return (uint64_t)data[(int64_t)data[0x100]];
00401449        }
00401449
00401482        puts("\x1b[0;31mError: Stack underflow\x1b[0;37m");
0040148c        exit(1);
0040148c        /* no return */
00401431    }
```

**Expected:** return value, but it's immediately discarded by our opcode.

### analysis: Opcodes 0x02, 0x03, 0x04, 0x05: ADD, SUB, MUL, DIV

Self explanatory. Take the top 2 items, perform an operation on them, then push the result back. For example, if the stack looked like [3, 2] and we executed 02, it would be [5]. Now what's curious is the division operation: Looks like we can't even do 0 / 1 for... some reason. Fine, whatever. We won't use this. But keep note of the order that the variables are divided: It's backwards compared to subtraction. Also note that it's signed integer division. Seems to imply our data isn't uint32_t* bu

```c
004015d6                case 2:
004015d6                {
004015d6                    push(data, pop(data) + pop(data));
004015d6                    break;
004015d6                }
00401618                case 3:
00401618                {
00401618                    push(data, pop(data) - pop(data));
00401618                    break;
00401618                }
0040165b                case 4:
0040165b                {
0040165b                    push(data, pop(data) * pop(data));
0040165b                    break;
0040165b                }
```

### analysis: Opcodes 0x02, 0x03, 0x04, 0x05: ADD, SUB, MUL, DIV (command 2)

Self explanatory. Take the top 2 items, perform an operation on them, then push the result back. For example, if the stack looked like [3, 2] and we executed 02, it would be [5]. Now what's curious is the division operation: Looks like we can't even do 0 / 1 for... some reason. Fine, whatever. We won't use this. But keep note of the order that the variables are divided: It's backwards compared to subtraction. Also note that it's signed integer division. Seems to imply our data isn't uint32_t* bu

```c
0040166f                case 5:
0040166f                {
0040166f                    int32_t rax_40 = pop(data);
00401681                    int32_t rax_42 = pop(data);
00401681
                            // checks if either number is 0
00401693                    if (!rax_40 || !rax_42)
00401693                    {
0040169f                        puts("\x1b[0;31mError: Refusing to divide when 0 is involved "
0040169f                        "anywhere at all for any reason.\x1b[0;37m");
004016a9                        exit(1);
004016a9                        /* no return */
00401693                    }
00401693
                            //          vvvvvvv- signed division, implemented as `idiv` in disassembly
004016c3                    push(data, (int64_t)rax_42 / rax_40);
0040166f                    break;
0040166f                }
```

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `pwn/lattia-vm-1/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/pwn/lattia-vm-1/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
