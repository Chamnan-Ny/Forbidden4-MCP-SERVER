# darcrackme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D066AA42C3C2B7AA`
> Repository: ByteBandits/writeups
> Original path: inferno-ctf-2019/rev/darkcrackme/vn-ki/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/inferno-ctf-2019/rev/darkcrackme/vn-ki/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Inferno CTF 2019
**Difficulty:** 

## Description

The binary asks for username and password when we run it. Opening the binary in ghidra, we see, Our username and password is the parameters to a function. When we look inside the function, we see that another string is constructed using our password and is check against the username. The function roughly does: For every character in input, get the index of character in one of 2 strings, depending on whether index is even or odd. Convert this index into binary. Interleave the 2 binary numbers to new number(Ex: if t1 is 0b1011 and t2 is -b1001 result is 0b11001011) This number is the character at the index Corresponding C code: I initialy rewrote the functions in python to inspect them: Once I

## Concept

Reproduce the documented solution for darcrackme and recover the flag.

## Objective

Reproduce the documented solution for darcrackme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- crackme

## Tools

python, pwntools, gdb, strings, ghidra

## Phases

### analysis: Points: 200

The binary asks for username and password when we run it. Opening the binary in ghidra, we see, Our username and password is the parameters to a function. When we look inside the function, we see that another string is constructed using our password and is check against the username. The function roughly does: For every character in input, get the index of character in one of 2 strings, depending on whether index is even or odd. Convert this index into binary. Interleave the 2 binary numbers to

```bash
./darkcrackme

||============================================||
||              DARK ARMY SAFE v2.0           ||
||~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~||
||                                            ||
|                                              |
|       / /        (\-"```"-/)       \ \       |
|      / /         //^\   /^\\        \ \      |
|     / /         ;/ ~_\ /_~ \;        \ \     |
|    / /           |  / \Y/ \  |        \ \    |
|   | |          (,  \0/ \0/  ,)         | |   |
|    \ \          |   /   \   |         / /    |
|     \ \         | (_\._./_) |        / /     |
|      \ \       )|\ \v-.-v/ /|(      / /      |
|       \ \     / ) \ `===' / ( \    / /       |
|               """           """              |
||~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~||
||  Only the top 1% of the 1% can crack me!   ||
||============================================||

Username :: asd
Password :: as
```

**Expected:** we see, Our username and password is the parameters to a function.

### analysis: Points: 200 (command 2)

The binary asks for username and password when we run it. Opening the binary in ghidra, we see, Our username and password is the parameters to a function. When we look inside the function, we see that another string is constructed using our password and is check against the username. The function roughly does: For every character in input, get the index of character in one of 2 strings, depending on whether index is even or odd. Convert this index into binary. Interleave the 2 binary numbers to

```c
iVar1 = strcmp(username,"1_4m_th3_wh1t3r0s3");
  if (iVar1 == 0) {
    iVar1 = FUN_004013f9(username,password);
    if (iVar1 == 1) {
      puts("\nAuthorised!!");
      printf("Here is my Dark Secret : ",local_e8);
    }
    else {
      puts("\nAre you trying to pwn the pwners");
    }
  }
```

**Expected:** we see, Our username and password is the parameters to a function.

### analysis: Points: 200 (command 3)

The binary asks for username and password when we run it. Opening the binary in ghidra, we see, Our username and password is the parameters to a function. When we look inside the function, we see that another string is constructed using our password and is check against the username. The function roughly does: For every character in input, get the index of character in one of 2 strings, depending on whether index is even or odd. Convert this index into binary. Interleave the 2 binary numbers to

```c
while( true ) {
    sVar2 = strlen(password);
    if (sVar2 <= (ulong)(long)local_20) break;
    local_44 = idx_in_1("ADGJLQETUOZCBM10",password[local_20]);
    local_48 = idx_in_1("sfhkwryipxvn5238",password[(long)local_20 + 1]);
    local_50 = to_bin(local_44);
    local_58 = to_bin(local_48);
    local_24 = 0;
    while ((int)local_24 < 8) {
      if ((local_24 & 1) == 0) {
        local_19 = local_50[(int)local_24 / 2];
      }
      else {
        local_19 = local_58[(int)local_24 / 2];
      }
      local_68[(int)local_24] = local_19;
      local_24 = local_24 + 1;
    }
    lVar1 = strtol(local_68,(char **)0x0,2);
    local_30[local_20 / 2] = (char)lVar1;
    local_20 = local_20 + 2;
  }
```

**Expected:** we see, Our username and password is the parameters to a function.

## Source

- Repository: `ByteBandits/writeups`
- Path: `inferno-ctf-2019/rev/darkcrackme/vn-ki/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/inferno-ctf-2019/rev/darkcrackme/vn-ki/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
