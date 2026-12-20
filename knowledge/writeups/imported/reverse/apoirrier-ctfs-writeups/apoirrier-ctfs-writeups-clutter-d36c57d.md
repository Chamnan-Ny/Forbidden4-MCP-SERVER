# Clutter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B608D9372C1B8CAC`
> Repository: apoirrier/CTFs-writeups
> Original path: DGHack2021/Reverse/Clutter.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Reverse/Clutter.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** DGHack 2021
**Difficulty:** 

## Description

This one was a mess. I opened the file with Ghidra, found the main function and then processed to fix all the wrong disassembly of Ghidra (mostly wrong functions calls and typing of arguments). There is a global data array of 64 integers that I called DAT, an local integer that I called fct initialized to DAT[9] and a local integer that I called state initialized to 0x13. The main function is composed of a while(True) loop, where at each iteration of the loop, some action is performed depending of the value of the fct variable (as if they were inline functions), similarly to a state machine. I also renamed some functions like ror1f, rol1f, strange[Operation]... but they actually don't really matter. I will list all those inline functions here:

## Concept

Reproduce the documented solution for Clutter and recover the flag.

## Objective

Reproduce the documented solution for Clutter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- fct == 0x6ca7afa7
- fct == 0x679dfce7
- fct == 0x66cbba27
- fct == 0x6a09e667

## Tools

python, gdb, file, ghidra

## Phases

### analysis: fct == 0x6ca7afa7

Basically changes DAT[10] to 9 and jumps to the next state.

```c
DAT[10] = 9;
state = 0x79;
fct = 0x6a09e667;
```

### analysis: fct == 0x679dfce7

This one changes the values of all DAT[i] for i >= 0x10 depending on the values already there, then compute a new state and jump to the node DAT[9].

```c
for (i = 0x10; (int)i < 0x40; i = i + 1) {
    iVar3 = strangeXor10(DAT[(int)(i + -2)]);
    uVar6 = DAT[(int)(i + -7)];
    iVar4 = strangeXor3(DAT[(int)(i + -0xf)]);
    DAT[(int)i] = iVar3 + uVar6 + iVar4 + DAT[(int)(i + -0x10)];
}
uVar2 = strangeXor3(0x679dfce7);
uVar5 = rol1f(state,7);
uVar6 = ror1f((uint)state,9);
state = strangeDiff(DAT[uVar6 & 0x3f],uVar5,uVar2);
fct = DAT[9];
```

### analysis: fct == 0x66cbba27

Just a jump.

```c
fct = 0x6a09e667;
```

### analysis: fct == 0x6a09e667

This function redirects to a node depending on the value of the state.

```c
uVar2 = ror1f(((uint)(state >> 6) | (uint)state > 7) | (uint)state * 2),8);
bVar1 = strangeXOR0(0xc3a65999);
state = (state ^ bVar1) & 0x3f;
fct = strangeXor3(uVar2);
fct = fct ^ 0x6a09e667
```

### analysis: fct == 0x6ac7a3a7

It performs DAT[DAT[10]] ^= DAT[DAT[10]+1]

```c
DAT[DAT[10] & 0xf] = DAT[DAT[10] & 0xf] ^ DAT[DAT[10] + 1 & 0xf];
state = 0x68;
fct = 0x6a09e667;
```

### analysis: fct == 0x70b9d067

This one implements kind of a switch logic: if DAT[10] is zero then goto DAT[0] else goto next state and decrement DAT[10].

```c
if (DAT[10] == 0) {
    fct = DAT[0];
}
else {
    DAT[10] = DAT[10] - 1;
    state = 0x79;
    fct = 0x6a09e667;
}
```

### analysis: fct == 0x78b38527

Definitely a complex function. First it changes the state. Let's call a = ((state ^ 4) & 0xf) and b = ((state ^ 7) & 0xf). Then this function performs the following: 1) DAT[a] = gcd(DAT[a], arguments[0]) - 1 2) it extracts the 4 bytes out of arguments[1] and puts them in local38. 3) it verifies that each byte is smaller than 16 and that they are in strictly increasing order. Let's call the 4 numbers x,y,z,t. 4) DAT[b] = DAT[x] ^ DAT[y] ^ DAT[z] ^ DAT[t] 5) DAT[a] = arguments[0] And then jump to

```c
state = (byte)DAT[(int)(state - 10)];
if ((arguments[0] > ((byte)(i << 3) & 0x1f))
    ;
    }
    if (((((local_38[3] & 0xfU) == local_38[3]) && ((local_38[2] & 0xfU) == local_38[2])) &&
        ((local_38[1] & 0xfU) == local_38[1])) &&
        ((((local_38[0] & 0xfU) == local_38[0] && ((byte)local_38[2] < (byte)local_38[3])) &&
        (((byte)local_38[1] < (byte)local_38[2] && ((byte)local_38[0] < (byte)local_38[1])))))
        ) {
    DAT[(int)((state ^ 7) & 0xf)] =
            DAT[(int)(uint)(byte)local_38[3]] ^ DAT[(int)(uint)(byte)local_38[2]] ^
            DAT[(int)(uint)(byte)local_38[1]] ^ DAT[(int)(local_38 & 0xff)];
    DAT[(int)((state ^ 4) & 0xf)] = arguments[0];
    fct = 0x6a09e667;
    }
    else {
    state = 0xdb;
    fct = 0x66cbba27;
    }
}
else {
    state = 0xea;
    fct = 0x66cbba27;
}
```

### analysis: fct == 0xdeadbeef

This is our winning function, but we also need DAT[63] to have the correct value.

```c
if (state == 0x28) {
    DAT[9] = fct;
    state = 0x13;
    fct = 0x6a09e667;
}
else {
    if (DAT[63] == 0xa3efa1d) {
    printf("Congrats!\nHere is your flag: \n",arguments & 0xffffffff,
            arguments >> 0x20);
    return 0;
    }
    fct = 0xdeaddead;
    state = 0;
}
```

### analysis: fct == 0x6df725a7

This is the function reading our arguments. There needs to be two integers written as hexadecimal.

```c
if ((uint)argc < 3) {
    state = 100;
}
else {
for (i = 1; i < 3; i = i + 1) {
    uVar7 = strtoul(argv[(int)i],(char **)0x0,0x10);
    arguments[(int)(i - 1)] = (uint)uVar7;
}
state = 0x42;
}
fct = 0x6a09e667;
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `DGHack2021/Reverse/Clutter.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Reverse/Clutter.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
