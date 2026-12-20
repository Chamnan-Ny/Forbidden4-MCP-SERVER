# Forensic Tea Party

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B8669192ADE8886`
> Repository: Dvd848/CTFs
> Original path: 2022_IntentCTF/Forensic_Tea_Party.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_IntentCTF/Forensic_Tea_Party.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2022 IntentCTF
**Difficulty:** 

## Description

Analyze the memory dump to find any suspicious processes and find the flag. A memory dump was attached.

## Concept

Analyze the memory dump to find any suspicious processes and find the flag. A memory dump was attached.

## Objective

Reproduce the documented solution for Forensic Tea Party and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, pwntools, strings, file, volatility, ghidra

## Phases

### exploitation: Solution

Let's start analyzing our memory dump using volatility. We start by extracting the process tree: We can see an interesting process labeled TeaParty, let's dump it: It's a .NET executable, we can decompile it with dotPeek. Full source code // Decompiled with JetBrains decompiler // Type: TeaParty.TeaParty // Assembly: TeaParty, Version={target_ip}, Culture=neutral, PublicKeyToken=null // MVID: C5228E40-9DB9-4613-9B66-CF1FA1BC1DA7 // Assembly location: E:\CTFs\intent\FTP\pid.4484.0x420000.exe using Sy

```bash
┌──(user@kali)-[~/CTFs/intent/FTP]
└─$ alias vol="python3 ~/utils/forensics/volatility3/vol.py"

┌──(user@kali)-[~/CTFs/intent/FTP]
└─$ export memdump=/media/sf_CTFs/intent/Forensic_Tea_Party/Windows10x64_AliceInWonderland-b4365e16.vmem/Windows10x64_AliceInWonderland-b4365e16.vmem

┌──(user@kali)-[~/CTFs/intent/FTP]
└─$ vol -f $memdump windows.pstree
Volatility 3 Framework 2.4.1
Progress:  100.00               PDB scanning finished
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime

4       0       System  0xa08ce048c440  123     -       N/A     False   2022-09-02 22:01:11.000000      N/A
* 280   4       smss.exe        0xa08ce1772040  3       -       N/A     False   2022-09-02 22:01:11.000000      N/A
** 476  280     smss.exe        0xa08ce1bb4580  0       -       1       False   2022-09-02 22:01:12.000000      2022-09-02 22:01:12.000000
*** 576 476     winlogon.exe    0xa08ce1ae6480  6       -       1       False   2022-09-02 22:01:12.000000      N/A
**** 760        576     fontdrvhost.ex  0xa08ce1a46080  5       -       1       False   2022-09-02 22:01:13.000000      N/A
**** 2460       576     userinit.exe    0xa08ce284b340  0       -       1       False   2022-09-02 22:01:15.000000      2022-09-02 22:01:37.000000
***** 2700      2460    explorer.exe    0xa08ce2853580  77      -       1       False   2022-09-02 22:01:15.000000      N/A
****** 3232     2700    MSASCuiL.exe    0xa08ce2db8580  4       -       1       False   2022-09-02 22:01:29.000000      N/A
****** 5912     2700    vmtoolsd.exe    0xa08ce304e080  8       -       1       False   2022-09-02 22:01:29.000000      N/A
****** 4484     2700    TeaParty.exe    0xa08ce26aa080  9       -       1       True    2022-09-02 22:26:18.000000      N/A
****** 6100     2700    OneDrive.exe    0xa08ce2eb1080  23      -       1       False   2022-09-02 22:01:31.000000      N/A
******* 6164    6100    Microsoft.Shar  0xa08ce30c1580  0       -       1       False   2022-09-02 22:01:32.000000      2022-09-02 22:01:43.000000
**** 960        576     dwm.exe 0xa08ce20d4080  11      -       1       False   2022-09-02 22:01:13.000000      N/A
*** 492 476     csrss.exe       0xa08ce1fbb080  12      -       1       False   2022-09-02 22:01:12.000000      N/A
* 1356  4       MemCompression  0xa08ce23e9280  18      -       N/A     False   2022-09-02 22:01:13.000000      N/A
```

**Expected:** ┌──(user@kali)-[~/CTFs/intent/FTP]
└─$ vol -f $memdump windows.memmap --dump --pid 4484

┌──(user@kali)-[~/CTFs/intent/FTP]
└─$ strings -n 32 pid.4484.dmp | grep -iP '^[0-9a-f]+$' | head
286954fbe19a4de865789fdf75cca5ea
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea

### exploitation: Solution (command 2)

Let's start analyzing our memory dump using volatility. We start by extracting the process tree: We can see an interesting process labeled TeaParty, let's dump it: It's a .NET executable, we can decompile it with dotPeek. Full source code // Decompiled with JetBrains decompiler // Type: TeaParty.TeaParty // Assembly: TeaParty, Version={target_ip}, Culture=neutral, PublicKeyToken=null // MVID: C5228E40-9DB9-4613-9B66-CF1FA1BC1DA7 // Assembly location: E:\CTFs\intent\FTP\pid.4484.0x420000.exe using Sy

```bash
┌──(user@kali)-[~/CTFs/intent/FTP]
└─$ vol -f $memdump windows.pslist --pid 4484 --dump
Volatility 3 Framework 2.4.1
Progress:  100.00               PDB scanning finished
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime        File output

4484    2700    TeaParty.exe    0xa08ce26aa080  9       -       1       True    2022-09-02 22:26:18.000000      N/A     pid.4484.0x420000.dmp

┌──(user@kali)-[~/CTFs/intent/FTP]
└─$ file pid.4484.0x420000.dmp
pid.4484.0x420000.dmp: PE32 executable (GUI) Intel 80386 Mono/.Net assembly, for MS Windows
```

**Expected:** ┌──(user@kali)-[~/CTFs/intent/FTP]
└─$ vol -f $memdump windows.memmap --dump --pid 4484

┌──(user@kali)-[~/CTFs/intent/FTP]
└─$ strings -n 32 pid.4484.dmp | grep -iP '^[0-9a-f]+$' | head
286954fbe19a4de865789fdf75cca5ea
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea

### exploitation: Solution (command 3)

Let's start analyzing our memory dump using volatility. We start by extracting the process tree: We can see an interesting process labeled TeaParty, let's dump it: It's a .NET executable, we can decompile it with dotPeek. Full source code // Decompiled with JetBrains decompiler // Type: TeaParty.TeaParty // Assembly: TeaParty, Version={target_ip}, Culture=neutral, PublicKeyToken=null // MVID: C5228E40-9DB9-4613-9B66-CF1FA1BC1DA7 // Assembly location: E:\CTFs\intent\FTP\pid.4484.0x420000.exe using Sy

Documented artifact:
private void Form1_Load(object sender, EventArgs e)
{
    TeaParty.TeaParty.InstallDriver(nameof (TeaParty), "C:\\Program Files\\AliceInWonderlandTeaParty\\TeaParty.sys");
    if (TeaParty.TeaParty.CheckDebugging())
    Environment.FailFast("Suspecting Anti-Analysis Environment");
    TeaParty.TeaParty.hookId = TeaParty.TeaParty.SetHook(TeaParty.TeaParty.hookProc);
    for (int index = 0; index < TeaParty.TeaParty.passcodeLength; ++index)
    TeaParty.TeaParty.buffers.Add("");
}

**Expected:** ┌──(user@kali)-[~/CTFs/intent/FTP]
└─$ vol -f $memdump windows.memmap --dump --pid 4484

┌──(user@kali)-[~/CTFs/intent/FTP]
└─$ strings -n 32 pid.4484.dmp | grep -iP '^[0-9a-f]+$' | head
286954fbe19a4de865789fdf75cca5ea
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea
9b1f18bc9e5569fb166a22ca6eb337a4
286954fbe19a4de865789fdf75cca5ea

## Source

- Repository: `Dvd848/CTFs`
- Path: `2022_IntentCTF/Forensic_Tea_Party.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_IntentCTF/Forensic_Tea_Party.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
