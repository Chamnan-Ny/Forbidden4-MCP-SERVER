# Windows Stands for Loser

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD43C27ECDF608DB`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Forensics/Windows_Stands_For_Loser/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Forensics/Windows_Stands_For_Loser/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

As they explain here : Fortunately, Microsoft seems to have leveraged the same code, or at least the same data structures, as the familiar Linux bash console. This allows use of the existing bash history recovery algorithm for WSL processes We found a bash process with pid 8888.

## Concept

As they explain here : Fortunately, Microsoft seems to have leveraged the same code, or at least the same data structures, as the familiar Linux bash console. This allows use of the existing bash history recovery algorithm for WSL processes We found a bash process with pid 8888.

## Objective

Reproduce the documented solution for Windows Stands for Loser and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Get context : Listing process
- Get context : Listing process (command 2)
- Get context : Listing process (command 3)
- Scan the heap..but first, where is the heap ?

## Tools

strings, file, volatility

## Phases

### analysis: Get context : Listing process

Perform the documented Get context : Listing process step.

```bash
p2 volatility/vol.py -f memdump.mem --profile=Win10x64_19045 pslist > pslist.txt
```

### analysis: Get context : Listing process (command 2)

Perform the documented Get context : Listing process step.

```bash
p2 volatility/vol.py -f memdump.mem --profile=Win10x64_19045 pstree > pstree.txt
```

### analysis: Get context : Listing process (command 3)

Perform the documented Get context : Listing process step.

```bash
Name                                                  Pid   PPid   Thds   Hnds Time
-------------------------------------------------- ------ ------ ------ ------ ----
 0xffffa38f09ca4040:System                              4      0    105      0 2023-05-10 17:44:07 UTC+0000
. 0xffffa38f111d4040:MemCompression                  1552      4     58      0 2023-05-10 17:44:12 UTC+0000
. 0xffffa38f0bdde040:smss.exe                         328      4      3      0 2023-05-10 17:44:07 UTC+0000
. 0xffffa38f09d02080:Registry                          72      4      4      0 2023-05-10 17:44:06 UTC+0000
...
 0xffffa38f10f1b2c0:svchost.exe                      1464    584      5      0 2023-05-10 17:45:20 UTC+0000
. 0xffffa38f11cd3080:ubuntu2204.exe                  5768   1464      4      0 2023-05-10 17:50:34 UTC+0000
.. 0xffffa38f129de080:wsl.exe                         872   5768      3      0 2023-05-10 17:53:19 UTC+0000
... 0xffffa38f1245f080:wslhost.exe                   8236    872      3      0 2023-05-10 17:53:19 UTC+0000
.... 0xffffa38f123c7080:conhost.exe                  6492   8236      4      0 2023-05-10 17:53:19 UTC+0000
.. 0xffffa38f11c1d080:conhost.exe                    4856   5768      6      0 2023-05-10 17:50:34 UTC+0000
...
 0xffffa38f11b8a080:bash                             8888   5128      1      0 2023-05-10 17:53:19 UTC+0000
```

### recon: Scan the heap..but first, where is the heap ?

I suggest to use volshell from now on With regular NT process, we can find the address of process heap in its PEB structure (field : "ProcessHeap"). The address of relative PEB is stored in _EPROCESS structure. (field : "Peb") Peb: A pointer to the Process Environment Block (PEB). Although this member (_EPROCESS.Peb) exists in kernel mode, it points to an address in user mode. The PEB contains pointers to the process’ DLL lists, current working directory, com- mand line arguments, environment va

```bash
p2 volatility/vol.py -f memdump.mem --profile=Win10x64_19045 volshell
```

### recon: Scan the heap..but first, where is the heap ? (command 2)

I suggest to use volshell from now on With regular NT process, we can find the address of process heap in its PEB structure (field : "ProcessHeap"). The address of relative PEB is stored in _EPROCESS structure. (field : "Peb") Peb: A pointer to the Process Environment Block (PEB). Although this member (_EPROCESS.Peb) exists in kernel mode, it points to an address in user mode. The PEB contains pointers to the process’ DLL lists, current working directory, com- mand line arguments, environment va

```bash
>>> dt("_EPROCESS")
>>> dt("_PEB")
```

### recon: Scan the heap..but first, where is the heap ? (command 3)

I suggest to use volshell from now on With regular NT process, we can find the address of process heap in its PEB structure (field : "ProcessHeap"). The address of relative PEB is stored in _EPROCESS structure. (field : "Peb") Peb: A pointer to the Process Environment Block (PEB). Although this member (_EPROCESS.Peb) exists in kernel mode, it points to an address in user mode. The PEB contains pointers to the process’ DLL lists, current working directory, com- mand line arguments, environment va

```bash
>>> ps()
#Name             PID    PPID   Offset
#...
#bash             8888   5128   0xffffa38f11b8a080
```

### analysis: Look for # characters

The goal here is to "find the timestamp member of the _hist_entry structure" (src). Given the fact that timestamp is in Unix format, instead of looking up for "#" only, I will narrow the search to "#1".. To do so, I made a quick script This is not the most efficient way because I catch a lot of junk data and this implies having to clean up the file but here are the values that stands out : 1. ~~Scan the heap~~ => 8888.dmp 2. ~~Look for # characters in heap segments.~~ => 0x30a100, 0x362d30, 0x37

```bash
i=0
with open("./8888.dmp", "rb") as f:
    while i < 915070976: #size of the dump
        diese = f.read(1)
        if not diese:
            break
        if diese == b"\x23": # "#"
            one = f.read(1)
            if one == b"\x31": # "1"
                next_data = f.read(9)
                with open("./8888_extracted_info.txt", "r") as f2:
                    f2.write(f"offset: {hex(i)} - #1")
                    for byte in next_data:
                        f2.write(f"{chr(byte)}")
                    f2.write(f"\n")
                i+=9
            i+=1
        i += 1
```

### analysis: Look for # characters (command 2)

The goal here is to "find the timestamp member of the _hist_entry structure" (src). Given the fact that timestamp is in Unix format, instead of looking up for "#" only, I will narrow the search to "#1".. To do so, I made a quick script This is not the most efficient way because I catch a lot of junk data and this implies having to clean up the file but here are the values that stands out : 1. ~~Scan the heap~~ => 8888.dmp 2. ~~Look for # characters in heap segments.~~ => 0x30a100, 0x362d30, 0x37

```bash
offset: 0x30a100 - #1683741543
offset: 0x362d30 - #1683741570
offset: 0x376d10 - #1683741539
```

### analysis: find the base address of the _hist_entry

First of all, what does the structure of _hist_entry look like? The offsets we found are the physical offsets in our process dumped memory file. We need to convert it to a virtual address in the context of the process. For example, we need to know the offset of "#1683741543" in the virtual context. To match these address, we can use the memmap plugin This plugins is very convenient because it give us exactly what we need The resulting mapping: 0x00007fffeca66000 0x0000000046eeb000 0x1000 0x30a00

```bash
p2 volatility/vol.py -f memdump.mem --profile=Win10x64_19045 memdump -p 8888 -D .
```

### analysis: find the base address of the _hist_entry (command 2)

First of all, what does the structure of _hist_entry look like? The offsets we found are the physical offsets in our process dumped memory file. We need to convert it to a virtual address in the context of the process. For example, we need to know the offset of "#1683741543" in the virtual context. To match these address, we can use the memmap plugin This plugins is very convenient because it give us exactly what we need The resulting mapping: 0x00007fffeca66000 0x0000000046eeb000 0x1000 0x30a00

```bash
Virtual            Physical             Size     DumpFileOffset
```

### analysis: find the base address of the _hist_entry (command 3)

First of all, what does the structure of _hist_entry look like? The offsets we found are the physical offsets in our process dumped memory file. We need to convert it to a virtual address in the context of the process. For example, we need to know the offset of "#1683741543" in the virtual context. To match these address, we can use the memmap plugin This plugins is very convenient because it give us exactly what we need The resulting mapping: 0x00007fffeca66000 0x0000000046eeb000 0x1000 0x30a00

```bash
offset: 0x30a100 => virtual: 0x00007fffeca66100
```

### analysis: Parse _hist_entry

Let's look up for the pointer reference. For this purpose, I used a hexadecimal editor (hexedit) and its search feature 0x00007fffeca66100 -> 00.61.a6.ec.ff.7f found at : @65B043D8 Hence, we can assume that our _hist_ structure should look like this: 0x00007fffecad02b0 and 0x00007fffeca66100 are virtual offset, so we can use volshell again, switch in the context of the process and try to read raw byte on our @ 0x00007fffecabed30 -> 30.ed.ab.ec.ff.7f found at : @65B04A08 0x00007fffecabc4c0 and 0x

```bash
65B043D0   B0 02 AD EC  FF 7F 00 00  00 61 A6 EC  FF 7F 00 00  .........a......
65B043E0   00 00 00 00  00 00 00 00  21 00 00 00  00 00 00 00  ........!.......
```

**Expected:** [_hist_entry] @ 0x65B043D8
0x0   : line           B0 02 AD EC  FF 7F 00 00
0x4   : timestamp      00 61 A6 EC  FF 7F 00 00
0x8   : data           0
...
[_hist_entry] @ 0x065B04A08
0x0   : line           C0 C4 AB EC  FF 7F 00 00
0x4   : timestamp      30 ED AB EC  FF 7F 00 00
0x8   : data           0

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Forensics/Windows_Stands_For_Loser/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Forensics/Windows_Stands_For_Loser/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
