# mandatory-rev

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B0E1668FE9570EC2`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: writeups/beginner/mandatory/Davidslingshot/README.md
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/beginner/mandatory/Davidslingshot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

I was given an ELF executable named mandatory. To understand how it works, I loaded it into Ghidra for static analysis.

## Concept

I was given an ELF executable named mandatory. To understand how it works, I loaded it into Ghidra for static analysis.

## Objective

Reproduce the documented solution for mandatory-rev and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 – Decompiled Code
- Step 3 – Finding `d4
- Step 4 – Inspecting Memory
- Step 5 – Extracting the Flag

## Tools

gdb, ghidra

## Phases

### analysis: Step 2 – Decompiled Code

Looking at the decompiled code, I found an interesting snippet: From this, it was clear: The flag is stored in d4. Each byte is XORed with 0x37 to decrypt it. The decrypted string is then compared against user input. So the task was: dump the bytes at d4 and XOR them with 0x37.

```c
local_10 = *(long *)(in_FS_OFFSET + 0x28);
for (local_dc = 0; local_dc < 0x19; local_dc = local_dc + 1) {
    local_d8[(int)local_dc] = d4[(int)local_dc] ^ 0x37; // XOR decryption
}
local_bf = 0;
printf("enter flag: ");
__isoc99_scanf("%127s",local_98);
iVar1 = strcmp(local_98,(char *)local_d8);
if (iVar1 == 0) {
    puts("correct!");
}
else {
    puts("wrong flag, try again.");
}
```

### analysis: Step 3 – Finding `d4`

Using gdb, I located d4 at memory address 0x4010:

```bash
gdb -q ./mandatory
Reading symbols from ./mandatory...
(No debugging symbols found in ./mandatory)
(gdb) info variables d4
All variables matching regular expression "d4":

Non-debugging symbols:
0x00000000004010  d4
(gdb) p &d4
$1 = ( *) 0x4010
```

### analysis: Step 4 – Inspecting Memory

Next, I dumped 25 bytes from that address: Clearly, these bytes didn’t look like plain ASCII → they needed to be XORed with 0x37.

```bash
(gdb) x/25bx 0x4010
0x4010 :   0x79 0x79 0x64 0x4c 0x40 0x07 0x68 0x45
0x4018 : 0x06 0x68 0x5b 0x07 0x41 0x04 0x68 0x45
0x4020 :0x41 0x04 0x45 0x44 0x06 0x59 0x50 0x4a
```

### flag_recovery: Step 5 – Extracting the Flag

Instead of writing an external script, I decrypted directly inside gdb with:

```bash
printf "%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c%c\n", \
((unsigned char*)0x4010)[0]^0x37, ((unsigned char*)0x4010)[1]^0x37, \
((unsigned char*)0x4010)[2]^0x37, ((unsigned char*)0x4010)[3]^0x37, \
((unsigned char*)0x4010)[4]^0x37, ((unsigned char*)0x4010)[5]^0x37, \
((unsigned char*)0x4010)[6]^0x37, ((unsigned char*)0x4010)[7]^0x37, \
((unsigned char*)0x4010)[8]^0x37, ((unsigned char*)0x4010)[9]^0x37, \
((unsigned char*)0x4010)[10]^0x37, ((unsigned char*)0x4010)[11]^0x37, \
((unsigned char*)0x4010)[12]^0x37, ((unsigned char*)0x4010)[13]^0x37, \
((unsigned char*)0x4010)[14]^0x37, ((unsigned char*)0x4010)[15]^0x37, \
((unsigned char*)0x4010)[16]^0x37, ((unsigned char*)0x4010)[17]^0x37, \
((unsigned char*)0x4010)[18]^0x37, ((unsigned char*)0x4010)[19]^0x37, \
((unsigned char*)0x4010)[20]^0x37, ((unsigned char*)0x4010)[21]^0x37, \
((unsigned char*)0x4010)[22]^0x37, ((unsigned char*)0x4010)[23]^0x37, \
((unsigned char*)0x4010)[24]^0x37
```

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `writeups/beginner/mandatory/Davidslingshot/README.md`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/beginner/mandatory/Davidslingshot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
