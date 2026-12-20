# rev ppc64lel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D2962B401F24FAE`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: rev/rev-ppc64lel/README.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/rev/rev-ppc64lel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

PPC64LEL ======== [ctftime]: https://ctftime.org/event/2833 PPC64 rev in a CTF??? LEL. Description We are dealing with a Linux ELF executable for little-endian PowerPC 64-bit. The README present in the challenge attachments gives us instructions to run the program in qemu-system-ppc64, which will be helpful later. Importing the file in our favorite disassembler/decompiler, we can find the main() function to start reverse engineering. To find it, we can simply look at the function list identified by the decompiler or check for xrefs to strings. In main(), the program is checking that a key is supplied as the only command-line argument. A function is then called to verify this key: if valid, it is then hashed (Blake2b) and used for a ChaCha20 stream cipher libsodiumto decrypt some hardcoded data in the binary (presumably the flag). Looking at the verifier function, which sits at 0x1000f258

## Concept

PPC64LEL ======== [ctftime]: https://ctftime.org/event/2833 PPC64 rev in a CTF??? LEL. Description We are dealing with a Linux ELF executable for little-endian PowerPC 64-bit. The README present in the challenge attachments gives us instructions to run the program in qemu-system-ppc64, which will be helpful later. Importing the file in our favorite disassembler/decompiler, we can find the main() function to start reverse engineering. To find it, we can simply look at the function list identified by the decompiler or check for xrefs to strings. In main(), the program is checking that a key is supplied as the only command-line argument. A function is then called to verify this key: if valid, it is then hashed (Blake2b) and used for a ChaCha20 stream cipher libsodiumto decrypt some hardcoded data in the binary (presumably the flag). Looking at the verifier function, which sits at 0x1000f258

## Objective

Reproduce the documented solution for rev ppc64lel and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Simple Checks, Not so Simple Results
- Simple Checks, Not so Simple Results (command 2)
- switch_endian(2)`???
- switch_endian(2)`??? (command 2)

## Tools

python, gdb, strings, file, ghidra, ida, radare2

## Phases

### analysis: Simple Checks, Not so Simple Results

The code looks pretty weird, and it does not seem like Ghidra understood much about it. The check however seems simple enough: it extracts 6 bits at some given positions from the key, concatenates them, and checks them against a known value (in this case 3). The if (... != 3) branch then seems to call into two other functions with similar signatures. However, looking at them, we can only see invalid instructions: Indeed, running the program in QEMU and supplying a dummy key, it will crash trying

```c
/**
 * Called as: FUN_10000b20(key,0xb5,0xee,0xfa,0x1b,0x172,0x8b);
 */
void FUN_10000b20(byte *key, ulonglong param_2, ulonglong param_3,
                  ulonglong param_4, ulonglong param_5, ulonglong param_6,
                  ulonglong param_7)
{
  ulonglong uVar1;

  uVar1 = (ulonglong)key[param_5 >> 3];
  if ((((int)(uint)key[param_3 >> 3] >> ((uint)param_3 & 7) & 1U) > 3] >> ((uint)param_4 & 7) & 1U) > 3] >> ((uint)param_5 & 7) & 1U) > 3] >> ((uint)param_6 & 7) & 1U) > 3] >> ((uint)param_7 & 7) & 1U) > 3] >> ((uint)param_2 & 7) & 1U) != 3) {
    FUN_10001350(key,0xd,0x112,0x69);
    FUN_10001700(key,0x14,0x165,0xa3,0xed,0x43,0x105);
    trapDoubleWordImmediate(0,uVar1,0x48);
    syscall();
    trapDoubleWordImmediate(0,0x16b,0x48);
    do {
      syscall();
    } while( true );
  }
  trapDoubleWordImmediate(0,uVar1,0x48);
  syscall();
  trapDoubleWordImmediate(0,0x16b,0x48);
  do {
    syscall();
  } while( true );
}
```

**Expected:** root@localhost:~# ./PPC64LEL 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
Illegal instruction
root@localhost:~# dmesg | grep PPC64LEL
[  105.310812] PPC64LEL[315]: illegal instruction (4) at 10001350 nip 10001350 lr 10000c28 code 1 in PPC64LEL[10000000+20000]
[  105.311227] PPC64LEL[315]: code: eba1ffe8 78630020 ebc1fff0 ebe1fff8 7c0803a6 4e800020 00000000 01000000
[  105.311260] PPC64LEL[315]: code: 00000900 60000000 60000000 60420000  007f4238 a602087c d8ff61fb
...
root@localhost:~# ./PPC64LEL 000000000000000000000000000000000000000000002000000000000040000000000000000000000000000000000000
Illegal instruction
root@localhost:~# dmesg | grep PPC64LEL | tail -n3
[  584.196370] PPC64LEL[335]: illegal instruction (4) at 100034a0 nip 100034a0 lr 1000143c code 1 in PPC64LEL[10000000+20000]
[  584.196479] PPC64LEL[335]: code: 7889e8c2 5484077e 7c6348ae 7c632630 7c6318f8 786307e0 4e800020 00000000
[  584.196499] PPC64LEL[335]: code: 00000000 00000000 60000000 60420000  007f4238 a602087c f0ffc1fb

### analysis: Simple Checks, Not so Simple Results (command 2)

The code looks pretty weird, and it does not seem like Ghidra understood much about it. The check however seems simple enough: it extracts 6 bits at some given positions from the key, concatenates them, and checks them against a known value (in this case 3). The if (... != 3) branch then seems to call into two other functions with similar signatures. However, looking at them, we can only see invalid instructions: Indeed, running the program in QEMU and supplying a dummy key, it will crash trying

```python
(1  '000000000000000000000000000000000000000000002000000000000040000000000000000000000000000000000000'
```

**Expected:** root@localhost:~# ./PPC64LEL 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
Illegal instruction
root@localhost:~# dmesg | grep PPC64LEL
[  105.310812] PPC64LEL[315]: illegal instruction (4) at 10001350 nip 10001350 lr 10000c28 code 1 in PPC64LEL[10000000+20000]
[  105.311227] PPC64LEL[315]: code: eba1ffe8 78630020 ebc1fff0 ebe1fff8 7c0803a6 4e800020 00000000 01000000
[  105.311260] PPC64LEL[315]: code: 00000900 60000000 60000000 60420000  007f4238 a602087c d8ff61fb
...
root@localhost:~# ./PPC64LEL 000000000000000000000000000000000000000000002000000000000040000000000000000000000000000000000000
Illegal instruction
root@localhost:~# dmesg | grep PPC64LEL | tail -n3
[  584.196370] PPC64LEL[335]: illegal instruction (4) at 100034a0 nip 100034a0 lr 1000143c code 1 in PPC64LEL[10000000+20000]
[  584.196479] PPC64LEL[335]: code: 7889e8c2 5484077e 7c6348ae 7c632630 7c6318f8 786307e0 4e800020 00000000
[  584.196499] PPC64LEL[335]: code: 00000000 00000000 60000000 60420000  007f4238 a602087c f0ffc1fb

### analysis: `switch_endian(2)`???

So... what exactly is going on with the rest of the code? The decompiler doesn't help much. We need to look at the disassembly. The negative branch of the above if statement looks like this: The tdi r0,0x48, which should be more clearly disassembled as tdi 0,r0,0x48 (ffs Ghidra plz), is effectively a no-op. The subsequent b branches ahead to a small piece of code that allocates space on the stack and performs the syscall 0x16b via the sc instruction. This corresponds to the very interesting swit

Documented artifact:
LAB_10000fa0                       XREF[1]:     10000c00(j)
10000fa0 48 00 00 08    tdi        r0,0x48
10000fa4 2c 00 00 48    b          LAB_10000fd0

                     LAB_10000fd0                       XREF[1]:     10000fa4(j)
10000fd0 01 fe 21 f8    stdu       r1,local_200(r1)
10000fd4 6b 01 00 38    li         r0,0x16b
10000fd8 02 00 00 44    sc         0x0
10000fdc 48 00 00 08    tdi        r0,0x48
10000fe0 48 00 00 48    b          LAB_10001028

                     LAB_10001028                       XREF[2]:     10000fe0(j), 10001034(j)
10001028 01 00 60 38    li         key,0x1
1000102c ea 00 00 38    li         r0,0xea
10001030 02 00 00 44    sc         0x0
10001034 f4 ff ff 4b    b          LAB_10001028

### analysis: `switch_endian(2)`??? (command 2)

So... what exactly is going on with the rest of the code? The decompiler doesn't help much. We need to look at the disassembly. The negative branch of the above if statement looks like this: The tdi r0,0x48, which should be more clearly disassembled as tdi 0,r0,0x48 (ffs Ghidra plz), is effectively a no-op. The subsequent b branches ahead to a small piece of code that allocates space on the stack and performs the syscall 0x16b via the sc instruction. This corresponds to the very interesting swit

```bash
powerpc64le-linux-gnu-objcopy -j .text --reverse-bytes=4 PPC64LEL PPC64LEL-rev
```

### analysis: Debugging

At this point, it should be clear that we are dealing with a good amount of mixed little-endian and big-endian code. In fact, according to Ghidra, we have interleaved chunks of instructions and data (i.e., unrecognized instructions) scattered everywhere in the .text section of the original binary: We are dealing with a tree of function calls where endianness may be switched between each call. What if we want to debug the program while it's running to see the actual code being executed, and what

```bash
qemu-system-ppc64 \
    -machine pseries,x-vof=off \
    -nographic \
    -drive file=debian-12-nocloud-ppc64el-20250316-2053.qcow2,index=0,media=disk,format=qcow2 \
    -drive file=./PPC64LEL,index=1,media=disk,format=raw \
    -gdb tcp::1234

# In another shell
gdb-multiarch -ex 'target remote :1234' -ex 'b *0x10000fd8' -ex 'c'

# In the QEMU VM (note that the key is not all zeroes)
cat /dev/sdb > PPC64LEL
chmod +x PPC64LEL
./PPC64LEL 000000000000000000000000000000000000000000002000000000000040000000000000000000000000000000000000
```

**Expected:** shown in the handout README will suffice.

### analysis: Debugging (command 2)

At this point, it should be clear that we are dealing with a good amount of mixed little-endian and big-endian code. In fact, according to Ghidra, we have interleaved chunks of instructions and data (i.e., unrecognized instructions) scattered everywhere in the .text section of the original binary: We are dealing with a tree of function calls where endianness may be switched between each call. What if we want to debug the program while it's running to see the actual code being executed, and what

Documented artifact:
10000fd0 01 fe 21 f8    stdu       r1,local_200(r1)
10000fd4 6b 01 00 38    li         r0,0x16b
10000fd8 02 00 00 44    sc         0x0
10000fdc 48 00 00 08    tdi        r0,0x48

**Expected:** shown in the handout README will suffice.

### analysis: Debugging (command 3)

At this point, it should be clear that we are dealing with a good amount of mixed little-endian and big-endian code. In fact, according to Ghidra, we have interleaved chunks of instructions and data (i.e., unrecognized instructions) scattered everywhere in the .text section of the original binary: We are dealing with a tree of function calls where endianness may be switched between each call. What if we want to debug the program while it's running to see the actual code being executed, and what

Documented artifact:
(gdb) b *0x10000fdc
Breakpoint 1 at 0x10000fdc
(gdb) c
Continuing.

Program received signal SIGTRAP, Trace/breakpoint trap.
0xdc0f001000000000 in ?? ()
(gdb) x/i $pc
=> 0xdc0f001000000000:	Cannot access memory at address 0xdc0f001000000000
(gdb) set endian big
The target is set to big endian.
(gdb) x/i $pc
=> 0x10000fdc:	b       0x10000fe4
(gdb)

**Expected:** shown in the handout README will suffice.

### analysis: Automation

We can keep playing around in the debugger or via manual byte-swapping, but there are a bit too many endianness switches involved to do everything by hand without losing our mind. If we take a look at the little endian functions that are correctly identified in Ghidra, we can start to understand how the whole thing works. A given verifier function can call multiple other functions of different endianness in a row, each time using the same pattern of tdi 0,r0,0x48; b +X; or b +8; ; to perform an

Documented artifact:
10000c9c fd ff 42 3f    subis      r26,r2,0x3
10000ca0 14 00 a0 3b    li         r29,0x14
10000ca4 00 98 5a 3b    subi       r26,r26,0x6800
10000ca8 65 01 80 3b    li         r28,0x165
10000cac a3 00 60 3b    li         r27,0xa3
10000cb0 ed 00 20 3b    li         r25,0xed
10000cb4 43 00 00 3b    li         r24,0x43
10000cb8 05 01 e0 3a    li         r23,0x105
10000cbc 08 00 00 48    b          LAB_10000cc4

                     LAB_10000cc4
10000cc4 01 fe 21 f8    stdu       r1,local_200(r1)
10000cc8 78 bb e9 7e    or         param_7,r23,r23
10000ccc 78 c3 08 7f    or         param_6,r24,r24
10000cd0 78 cb 27 7f    or         param_5,r25,r25
10000cd4 78 db 66 7f    or         param_4,r27,r27
10000cd8 78 e3 85 7f    or         param_3,r28,r28
10000cdc 78 eb a4 7f    or         param_2,r29,r29
10000ce0 78 fb e3 7f    or         key,r31,r31
10000ce4 a6 03 49 7f    mtspr      CTR,r26
10000ce8 21 04 80 4e    bctrl

### analysis: Automation (command 2)

We can keep playing around in the debugger or via manual byte-swapping, but there are a bit too many endianness switches involved to do everything by hand without losing our mind. If we take a look at the little endian functions that are correctly identified in Ghidra, we can start to understand how the whole thing works. A given verifier function can call multiple other functions of different endianness in a row, each time using the same pattern of tdi 0,r0,0x48; b +X; or b +8; ; to perform an

```bash
while :; do
    ./PPC64LEL aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
    sleep .05
done
```

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `rev/rev-ppc64lel/README.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/rev/rev-ppc64lel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
