---
id: challenge-reversing-tools-basic-methods-f82d53
name: Reversing Tools & Basic Methods
description: Software: ReverseKit: https://github.com/zer0condition/ReverseKit
category: reverse
triggers: [reversing tools basic methods, decompilation, unknown, reversing, tools, basic, methods]
tools: [python, gdb, file, cyberchef, x64dbg, git, jadx]
artifacts: [.txt, .pdf]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-5ca9113716b2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# Reversing Tools & Basic Methods

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-5ca9113716b2.json` (`TECH-6FAD0E3FEE9653AA`)
**Source validation:** `imported`

## When to use

- Reversing Tools & Basic Methods
- decompilation
- Unknown

## Steps

### 1. DNSpy Logging

In order to make DNSpy log some information in a file, you could use this snippet: Documented artifact: using System.IO; path = "C:\\inetpub\\temp\\MyTest2.txt"; File.AppendAllText(path, "Password: " + password + "\n");

### 2. DNSpy Debugging

In order to debug code using DNSpy you need to: First, change the Assembly attributes related to debugging: From: To: And click on compile: Then save the new file via _File >> Save module..._: This is necessary because if you don't do this, at runtime several optimisations will be applied to the code and it could be possible that while debugging a break-point is never hit or some variables don't exist. Then, if your .NET application is being run by IIS you can restart it with: Then, in order to Documented artifact: [assembly: Debuggable(DebuggableAttribute.DebuggingModes.Default | DebuggableAttribute.DebuggingModes.DisableOptimizations | DebuggableAttribute.DebuggingModes.IgnoreSymbolStoreSequencePoints | DebuggableAttribute.DebuggingModes.EnableEditAndContinue)]

**Expected:** [assembly: Debuggable(DebuggableAttribute.DebuggingModes.IgnoreSymbolStoreSequencePoints)] ... iisreset /noforce

### 3. Deobfuscating shellcode and getting executed functions

You should try scdbg.\ It will tell you things like which functions is the shellcode using and if the shellcode is decoding itself in memory. scDbg also counts with a graphical launcher where you can select the options you want and execute the shellcode The Create Dump option will dump the final shellcode if any change is done to the shellcode dynamically in memory (useful to download the decoded shellcode). The start offset can be useful to start the shellcode at a specific offset. The Debug Sh

```bash
scdbg.exe -f shellcode # Get info
scdbg.exe -f shellcode -r #show analysis report at end of run
scdbg.exe -f shellcode -i -r #enable interactive hooks (file and network) and show analysis report at end of run
scdbg.exe -f shellcode -d #Dump decoded shellcode
scdbg.exe -f shellcode /findsc #Find offset where starts
scdbg.exe -f shellcode /foff 0x0000004D #Start the executing in that offset
```

### 4. [Movfuscator](https://github.com/xoreaxeaxeax/movfuscator)

This obfuscator modifies all the instructions for mov(yeah, really cool). It also uses interruptions to change executions flows. For more information about how does it works: https://www.youtube.com/watch?v=2VF\_wPkiBJY https://github.com/xoreaxeaxeax/movfuscator/blob/master/slides/domas\_2015\_the\_movfuscator.pdf If you are lucky demovfuscator will deofuscate the binary. It has several dependencies And install keystone (apt-get install cmake; mkdir build; cd build; ../make-share.sh; make insta

**Expected:** apt-get install libcapstone-dev apt-get install libz3-dev

### 5. GBA - Game Body Advance

If you get the binary of a GBA game you can use different tools to emulate and debug it: no$gba (_Download the debug version_) - Contains a debugger with interface mgba - Contains a CLI debugger gba-ghidra-loader - Ghidra plugin GhidraGBA - Ghidra plugin In no$gba, in _Options --> Emulation Setup --> Controls_\*\* \*\* you can see how to press the Game Boy Advance buttons When pressed, each key has a value to identify it: So, in this kind of program, the interesting part will be how the program Documented artifact: A = 1 B = 2 SELECT = 4 START = 8 RIGHT = 16 LEFT = 32 UP = 64 DOWN = 128 R = 256 L = 256

### 6. GBA - Game Body Advance (command 2)

If you get the binary of a GBA game you can use different tools to emulate and debug it: no$gba (_Download the debug version_) - Contains a debugger with interface mgba - Contains a CLI debugger gba-ghidra-loader - Ghidra plugin GhidraGBA - Ghidra plugin In no$gba, in _Options --> Emulation Setup --> Controls_\*\* \*\* you can see how to press the Game Boy Advance buttons When pressed, each key has a value to identify it: So, in this kind of program, the interesting part will be how the program

```bash
void FUN_080015a8(void)

{
  ushort uVar1;
  undefined4 uVar2;
  undefined4 uVar3;
  ushort uVar4;
  int iVar5;
  ushort *puVar6;
  undefined *local_2c;
  
  DISPCNT = 0x1140;
  FUN_08000a74();
  FUN_08000ce4(1);
  DISPCNT = 0x404;
  FUN_08000dd0(&DAT_02009584,0x6000000,&DAT_030000dc);
  FUN_08000354(&DAT_030000dc,0x3c);
  uVar4 = DAT_030004d8;
```

### 7. GBA - Game Body Advance (command 3)

If you get the binary of a GBA game you can use different tools to emulate and debug it: no$gba (_Download the debug version_) - Contains a debugger with interface mgba - Contains a CLI debugger gba-ghidra-loader - Ghidra plugin GhidraGBA - Ghidra plugin In no$gba, in _Options --> Emulation Setup --> Controls_\*\* \*\* you can see how to press the Game Boy Advance buttons When pressed, each key has a value to identify it: So, in this kind of program, the interesting part will be how the program

```bash
do {
    DAT_030004da = uVar4; //This is the last key pressed
    DAT_030004d8 = KEYINPUT | 0xfc00;
    puVar6 = &DAT_0200b03c;
    uVar4 = DAT_030004d8;
    do {
      uVar2 = DAT_030004dc;
      uVar1 = *puVar6;
      if ((uVar1 & DAT_030004da & ~uVar4) != 0) {
```

## Placeholders to review

`DISPCNT`, `DAT_02009584`, `FUN_08000354`, `KEYINPUT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
