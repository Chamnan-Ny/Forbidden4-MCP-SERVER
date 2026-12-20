# Frida 0xB

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DFEFB5F460BAAF50`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_0xB/Solution/Solution.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0xB/Solution/Solution.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The main goal of this challenge is to introduce temporary patching instructions with frida. So let's install and open the application. Nothing much. Clicking the button doesn't output anything. Let's use jadx. At the start of the decompilation, we can see the declaration of a native function getFlag(). At the bottom, we can see that the application loads frida0xb.so using System.loadLibrary(). In the onCreate method, it calls the getFlag() method in the native function. It doesn't take any arguments, nor does it return anything. Now let's analyze this library file using ghidra. First decompile the apk with anytool you prefer then select the library for your architecture. I will be examining the x86 library as my emulator is based on x86. Now let's load the libfrida0xb.so file into ghidra. Now let's examine the getFlag() function. If we check the decompilation, it doesn't make any sense.

## Concept

The main goal of this challenge is to introduce temporary patching instructions with frida. So let's install and open the application. Nothing much. Clicking the button doesn't output anything. Let's use jadx. At the start of the decompilation, we can see the declaration of a native function getFlag(). At the bottom, we can see that the application loads frida0xb.so using System.loadLibrary(). In the onCreate method, it calls the getFlag() method in the native function. It doesn't take any arguments, nor does it return anything. Now let's analyze this library file using ghidra. First decompile the apk with anytool you prefer then select the library for your architecture. I will be examining the x86 library as my emulator is based on x86. Now let's load the libfrida0xb.so file into ghidra. Now let's examine the getFlag() function. If we check the decompilation, it doesn't make any sense.

## Objective

Reproduce the documented solution for Frida 0xB and recover the flag.

## Prerequisites

- Basics of Reverse Engineering using jadx. Ability to understand Java code. Capability to write small JavaScript snippets. Familiarity with adb. Rooted device. Basics of x86/ARM64 assembly and reversing.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0xB
- Challenge 0xB (command 2)
- Patching using X86Writer
- Patching using X86Writer (command 2)

## Tools

file, ghidra, jadx, frida

## Phases

### analysis: Challenge 0xB

The main goal of this challenge is to introduce temporary patching instructions with frida. So let's install and open the application. Nothing much. Clicking the button doesn't output anything. Let's use jadx. At the start of the decompilation, we can see the declaration of a native function getFlag(). At the bottom, we can see that the application loads frida0xb.so using System.loadLibrary(). In the onCreate method, it calls the getFlag() method in the native function. It doesn't take any argum

```javascript
var writer = new X86Writer();

try {
  // Insert instructions

  // Flush the changes to memory
  writer.flush();

} finally {
  // Dispose of the X86Writer to free up resources
  writer.dispose();
}
```

**Expected:** output anything.

### analysis: Challenge 0xB (command 2)

The main goal of this challenge is to introduce temporary patching instructions with frida. So let's install and open the application. Nothing much. Clicking the button doesn't output anything. Let's use jadx. At the start of the decompilation, we can see the declaration of a native function getFlag(). At the bottom, we can see that the application loads frida0xb.so using System.loadLibrary(). In the onCreate method, it calls the getFlag() method in the native function. It doesn't take any argum

Documented artifact:
00020e1c c7  45  f0       MOV        dword ptr [EBP  + local_14 ],0xdeadbeef
                 ef  be  ad  de
        00020e23 81  7d  f0       CMP        dword ptr [EBP  + local_14 ],0x539
                 39  05  00  00
        00020e2a 0f  85  d8       JNZ        LAB_00020f08
                 00  00  00

**Expected:** output anything.

### analysis: Patching using X86Writer

Let's start by finding the address of the JNZ instruction we want to patch. We can find the offset by subtracting 0x20e2a with the base 0x00010000. Now to get the actual address we can use add this offset with the base address. Let's write our script. Now we need to place the NOP instruction in the place of the JNZ instruction. To place a NOP instruction we can use the method putNop() You can refer the documentation for this. https://frida.re/docs/javascript-api/#x86writer Before updating the sc

```javascript
var jnz = Process.getModuleByName("libfrida0xb.so").base.add(0x20e2a - 0x00010000);
var writer = new X86Writer(jnz);

try {

  writer.flush();

} finally {

  writer.dispose();
}
```

**Expected:** [Android Emulator 5554::com.ad2001.frida0xb ]-> Process.getModuleByName("libfrida0xb.so").base
"0xc2083000"
...
[Android Emulator 5554::com.ad2001.frida0xb ]-> Process.getModuleByName("libfrida0xb.so").base.add(0x20e2a - 0x00010000)
"0xc2093e2a"
...
00020e2a 0f  85  d8       JNZ        LAB_00020f08
                 00  00  00
        00020e30 8b  5d  dc       MOV        EBX ,dword ptr [EBP  + local_28 ]
...
Memory.protect(address, size, protection);
...
Memory.protect(jnz, 0x1000, "rwx");

### analysis: Patching using X86Writer (command 2)

Let's start by finding the address of the JNZ instruction we want to patch. We can find the offset by subtracting 0x20e2a with the base 0x00010000. Now to get the actual address we can use add this offset with the base address. Let's write our script. Now we need to place the NOP instruction in the place of the JNZ instruction. To place a NOP instruction we can use the method putNop() You can refer the documentation for this. https://frida.re/docs/javascript-api/#x86writer Before updating the sc

```javascript
var jnz = Process.getModuleByName("libfrida0xb.so").base.add(0x20e2a - 0x00010000);
Memory.protect(jnz, 0x1000, "rwx");
var writer = new X86Writer(jnz);

try {

  writer.putNop()
  writer.putNop()
  writer.putNop()
  writer.putNop()
  writer.putNop()
  writer.putNop()

  writer.flush();

} finally {

  writer.dispose();
}
```

**Expected:** [Android Emulator 5554::com.ad2001.frida0xb ]-> Process.getModuleByName("libfrida0xb.so").base
"0xc2083000"
...
[Android Emulator 5554::com.ad2001.frida0xb ]-> Process.getModuleByName("libfrida0xb.so").base.add(0x20e2a - 0x00010000)
"0xc2093e2a"
...
00020e2a 0f  85  d8       JNZ        LAB_00020f08
                 00  00  00
        00020e30 8b  5d  dc       MOV        EBX ,dword ptr [EBP  + local_28 ]
...
Memory.protect(address, size, protection);
...
Memory.protect(jnz, 0x1000, "rwx");

### analysis: Patching using X86Writer (command 3)

Let's start by finding the address of the JNZ instruction we want to patch. We can find the offset by subtracting 0x20e2a with the base 0x00010000. Now to get the actual address we can use add this offset with the base address. Let's write our script. Now we need to place the NOP instruction in the place of the JNZ instruction. To place a NOP instruction we can use the method putNop() You can refer the documentation for this. https://frida.re/docs/javascript-api/#x86writer Before updating the sc

Documented artifact:
PS C:\Users\ajind> frida -U -f com.ad2001.frida0xb

**Expected:** [Android Emulator 5554::com.ad2001.frida0xb ]-> Process.getModuleByName("libfrida0xb.so").base
"0xc2083000"
...
[Android Emulator 5554::com.ad2001.frida0xb ]-> Process.getModuleByName("libfrida0xb.so").base.add(0x20e2a - 0x00010000)
"0xc2093e2a"
...
00020e2a 0f  85  d8       JNZ        LAB_00020f08
                 00  00  00
        00020e30 8b  5d  dc       MOV        EBX ,dword ptr [EBP  + local_28 ]
...
Memory.protect(address, size, protection);
...
Memory.protect(jnz, 0x1000, "rwx");

### analysis: Frida 17+ Recommended Approach (Memory.patchCode)

In Frida 17+, the recommended way to patch code is to use Memory.patchCode() instead of Memory.protect() + X86Writer/Arm64Writer. This API handles memory protection changes automatically and is more reliable. For x86, the equivalent would be: Okay, now let's run this script and see what happens. Let's click the button and check the log. As expected we got the flag.

```javascript
Process.attachModuleObserver({
    onAdded: function(module) {
        if (module.name === "libfrida0xb.so") {
            console.log(`Found libfrida0xb.so at: ${module.base}`);
            const targetAddress = module.base.add(0x15248);

            Memory.patchCode(targetAddress, 4, (code) => {
                const cw = new Arm64Writer(code, { pc: targetAddress });
                cw.putNop();
                cw.flush();
                console.log(`Instruction at ${targetAddress} successfully patched with NOP!`);
            });
        }
    },
    onRemoved: function(module) {}
});
```

### analysis: Frida 17+ Recommended Approach (Memory.patchCode) (command 2)

In Frida 17+, the recommended way to patch code is to use Memory.patchCode() instead of Memory.protect() + X86Writer/Arm64Writer. This API handles memory protection changes automatically and is more reliable. For x86, the equivalent would be: Okay, now let's run this script and see what happens. Let's click the button and check the log. As expected we got the flag.

```javascript
Process.attachModuleObserver({
    onAdded: function(module) {
        if (module.name === "libfrida0xb.so") {
            console.log(`Found libfrida0xb.so at: ${module.base}`);
            const targetAddress = module.base.add(0x10e2a); // x86 offset

            Memory.patchCode(targetAddress, 6, (code) => {
                const cw = new X86Writer(code, { pc: targetAddress });
                for (let i = 0; i < 6; i++) {
                    cw.putNop();
                }
                cw.flush();
                console.log(`Instruction at ${targetAddress} successfully patched with 6 NOPs!`);
            });
        }
    },
    onRemoved: function(module) {}
});
```

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_0xB/Solution/Solution.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0xB/Solution/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
