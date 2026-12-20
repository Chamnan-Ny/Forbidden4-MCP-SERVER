# Proofmark

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9B0C7AD908ED39A7`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: mobile/Proofmark/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/mobile/Proofmark/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Proofmark 17th July 2026 Prepared By: lawbyte Challenge Author: lawbyte Difficulty: Medium

## Concept

The player gets one file, proofmark.apk. Installing it gives a small 3D game. You play Elric Ashspar, and you walk down from Crownspire's outer ruin, through the Ash-Vault, to the assay anvil at the bottom. Elric carries a ring. The ring has three values called wards and a fourth called the bite, and the HUD prints all four as you walk. The cutting-stations in the Ash-Vault are the only thing in the game that changes them. At the bottom is the anvil. Standing at it and pressing STRIKE submits the ring to the assay. File the ring at the stations, strike, and the assay refuses it. That was the only strike the game allows. Two things follow from this. The assay wants one specific ring, and the

## Objective

Reproduce the documented solution for Proofmark and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Android APK structure and native library extraction
- Basic ARM64 static analysis with Ghidra or an equivalent
- Reading optimized decompiler output
- Using a memory editor on Android (Frida, GameGuardian)

## Tools

python, strings, file, ghidra, radare2, frida

## Phases

### analysis: Step 1: Pull the native library out of the APK

An APK is a ZIP. List it and look for the game's own code, not the engine's: Two ABIs, same code. Take the arm64 one, since that is what a phone runs: It is stripped, but only 10 KB, so there is very little to read. The few surviving strings give us a map: RefCounted and the _library_init suffix are Godot GDExtension conventions. A GDExtension is a native library that registers classes the game's script can call. So this library publishes a class named Proofmark with three methods: reseal, submi

```bash
unzip -l proofmark.apk | grep libproofmark
```

**Expected:** 9800  lib/arm64-v8a/libproofmark.arm64.so
    10376  lib/x86_64/libproofmark.x86_64.so
...
ELF 64-bit LSB shared object, ARM aarch64, dynamically linked, stripped

### analysis: Step 1: Pull the native library out of the APK (command 2)

An APK is a ZIP. List it and look for the game's own code, not the engine's: Two ABIs, same code. Take the arm64 one, since that is what a phone runs: It is stripped, but only 10 KB, so there is very little to read. The few surviving strings give us a map: RefCounted and the _library_init suffix are Godot GDExtension conventions. A GDExtension is a native library that registers classes the game's script can call. So this library publishes a class named Proofmark with three methods: reseal, submi

```bash
unzip -o proofmark.apk "lib/arm64-v8a/libproofmark.arm64.so" -d apk
file apk/lib/arm64-v8a/libproofmark.arm64.so
```

**Expected:** 9800  lib/arm64-v8a/libproofmark.arm64.so
    10376  lib/x86_64/libproofmark.x86_64.so
...
ELF 64-bit LSB shared object, ARM aarch64, dynamically linked, stripped

### analysis: Step 1: Pull the native library out of the APK (command 3)

An APK is a ZIP. List it and look for the game's own code, not the engine's: Two ABIs, same code. Take the arm64 one, since that is what a phone runs: It is stripped, but only 10 KB, so there is very little to read. The few surviving strings give us a map: RefCounted and the _library_init suffix are Godot GDExtension conventions. A GDExtension is a native library that registers classes the game's script can call. So this library publishes a class named Proofmark with three methods: reseal, submi

```bash
strings apk/lib/arm64-v8a/libproofmark.arm64.so | grep -iE 'proof|reseal|submit|cert|RefCounted'
```

**Expected:** 9800  lib/arm64-v8a/libproofmark.arm64.so
    10376  lib/x86_64/libproofmark.x86_64.so
...
ELF 64-bit LSB shared object, ARM aarch64, dynamically linked, stripped

### analysis: Step 2: Decompile it

Ghidra headless keeps the run repeatable: DumpDecomp.py dumps every function to one file, which is easier to read than clicking through a stripped binary: That gives 28 functions. Ghidra names exactly one of them, so that is the way in.

```bash
export JAVA_HOME="/c/Program Files/Android/Android Studio/jbr"
"$GHIDRA/support/analyzeHeadless.bat" ./ghproj ovproj \
    -import apk/lib/arm64-v8a/libproofmark.arm64.so \
    -scriptPath . -postScript DumpDecomp.py "$PWD/decomp.c" \
    -deleteProject
```

### analysis: Step 2: Decompile it (command 2)

Ghidra headless keeps the run repeatable: DumpDecomp.py dumps every function to one file, which is easier to read than clicking through a stripped binary: That gives 28 functions. Ghidra names exactly one of them, so that is the way in.

```python
from ghidra.app.decompiler import DecompInterface
from ghidra.util.task import ConsoleTaskMonitor

dec = DecompInterface()
dec.openProgram(currentProgram)
mon = ConsoleTaskMonitor()
out = open(getScriptArgs()[0], "w")
for fn in currentProgram.getFunctionManager().getFunctions(True):
    res = dec.decompileFunction(fn, 90, mon)
    out.write("\n// ===== %s @ %s =====\n" % (fn.getName(), fn.getEntryPoint()))
    out.write(res.getDecompiledFunction().getC() if res.decompileCompleted() else "// failed\n")
out.close()
```

### analysis: Step 3: Find the two functions that matter

proofmark_library_init is the GDExtension entry point. It looks up engine functions by name and registers a callback: FUN_00102308 builds the strings Proofmark, reseal, submit, certificate, and binds each name to a function. Following those binds gives us: submit is the assay. Start there.

```c
// proofmark_library_init @ 0x102130
DAT_00104e98 = (*param_1)("classdb_register_extension_class6");
DAT_00104ea0 = (*param_1)("classdb_register_extension_class_method");
DAT_00104ea8 = (*param_1)("classdb_construct_object2");
...
*(code **)(param_3 + 4) = FUN_00102308;   // initialize
```

**Expected:** gives us: submit is the assay.

### analysis: Step 4: Read `submit`

It is short, and it explains the whole design: Four things, in order. The state is fixed (1). The compare reads the 16 bytes of state as two 64-bit words, so the four little-endian int32 values are (0x53, 0x43, 0x37, 0x1CE). In HUD terms that is wards 83 / 67 / 55 and bite 462. Call it TARGET. The hallmark gets stretched (2). Before anything else, the caller's hallmark runs through 1,200,000 rounds of mixing. The flag is encrypted (3). The stretched value seeds a keystream, which is XORed over 2

```c
// submit(state*, len, hallmark, out*, out_cap)   @ 0x101ff4
if ((param_2 == 0x10) &&
    (*param_1 == 0x4300000053 && param_1[1] == 0x1ce00000037)) {   // (1)

    iVar3 = 1200000;                                                // (2)
    do {
        uVar5   = (param_3 + 0xc2b2ae35 ^ (param_3 + 0xc2b2ae35) >> 0x10) * -0x7a143595;
        param_3 = (uVar5 ^ uVar5 >> 0xd) * -0x3d4d51cb;
        param_3 =  param_3 ^ param_3 >> 0x10;
    } while (--iVar3 != 0);

    uVar5 = (param_3 ^ 0x85ebca6b ^ ...) * -0x7a143595;              // (3)
    do {
        uVar5 = (uVar5 + 0xc2b2ae35 ^ ...) * -0x7a143595;
        uVar1 = (uVar5 ^ uVar5 >> 0xd) * -0x3d4d51cb;
        uVar5 = uVar1 ^ uVar1 >> 0x10;
        *(byte*)(local_40 + lVar4) = (&DAT_00100580)[lVar4] ^ (byte)(uVar1 >> 0x18);
        lVar4 = lVar4 + 1;
    } while (lVar4 != 0x1c);

    if (local_40[0] == 0x7b425448) {                                // (4)
        memcpy(param_4, local_40, ...);
        return 2;                                                    // ACCEPTED
    }
    return 1;                                                        // REJECT_TOKEN
}
return 0;                                                            // REJECT_STATE
```

### analysis: Step 4: Read `submit` (command 2)

It is short, and it explains the whole design: Four things, in order. The state is fixed (1). The compare reads the 16 bytes of state as two 64-bit words, so the four little-endian int32 values are (0x53, 0x43, 0x37, 0x1CE). In HUD terms that is wards 83 / 67 / 55 and bite 462. Call it TARGET. The hallmark gets stretched (2). Before anything else, the caller's hallmark runs through 1,200,000 rounds of mixing. The flag is encrypted (3). The stretched value seeds a keystream, which is XORed over 2

```c
uint32_t mix(uint32_t x) {
    x ^= x >> 16; x *= 0x85EBCA6B;
    x ^= x >> 13; x *= 0xC2B2AE35;
    x ^= x >> 16; return x;
}
```

### analysis: Step 5: See why the shortcuts fail

Editing the state in memory gets the wards and bite to 83 / 67 / 55 / 462, which is exactly what submit demands. The assay still refuses, because the hallmark that travels with the state is now stale. The next idea is to ask the library for the hallmark. reseal computes it, and the game calls it to keep the value in step while the player files wards. Its tail explains why it is a dead end: reseal only returns the true hash for a ring the game could have produced: every ward within [0, 24], and b

```c
// reseal tail @ 0x101f18
if ((param_2 == 0x10) && (*param_1 > 0xd) * -0x3d4d51cb;
return uVar9 ^ uVar9 >> 0x10 ^ 0xbadf00d;
```

**Expected:** returns the true hash for a ring the game could have produced: every ward within [0, 24], and bite == s0 + 2*s1 + 3*s2.

### analysis: Step 6: Find the VM inside `reseal`

The front of reseal computes the hash, and it does not look like arithmetic: Fetch a byte, switch on it, move a cursor, repeat. That is an interpreter. It keeps 8 registers, a small return stack, and reads its program from a buffer on the stack. The hash is not written in ARM64 at all. It is written in a made-up instruction set, so reading the ARM64 only tells us how the machine works, not what it computes. Decoding each branch of the if ladder gives the full instruction set:

```c
uVar9 = 0;
local_60 = DAT_00100500; uStack_58 = DAT_00100518; local_50 = DAT_00100548; ...
do {
    bVar1 = *(byte *)((long)&local_60 + uVar9);   // fetch a byte
    ...
    if (bVar1 == 0x7a) { /* r[a] = imm32          */ }
    else if (bVar1 == 0x5e) { /* r[a] = input[r[b]] */ }
    else if (bVar1 == 0x84) { /* r[a] ^= r[b]     */ }
    else if (bVar1 == 0x1a) { /* push pc, jump    */ }
    else if (bVar1 == 0xf5) { /* pop pc           */ }
    ...
} while (--iVar4 != 0);
```

**Expected:** return stack, and reads its program from a buffer on the stack.

### analysis: Step 7: Rebuild the program

Now we need the program bytes. Reading 95 bytes straight from 0x500 and decoding them produces nonsense after the second instruction. The reason is in the decompiler output above. The loads read DAT_00100500, then 0x518, then 0x548, then 0x510. The addresses are out of order. The compiler split the program into 8-byte pieces, scattered them through .rodata, and emits stores that put them back together on the stack. Reading .rodata top to bottom gives those pieces shuffled. So follow the stores,

```python
d = open("libproofmark.arm64.so", "rb").read()
# file offset == vaddr - 0x100000 in this PIE .so
order = [0x500, 0x518, 0x548, 0x510, 0x528, 0x538, 0x508, 0x550, 0x530, 0x520, 0x540]
prog  = b"".join(d[v:v+8] for v in order)
prog += bytes([0xb6, 0x03, 0x10, 0x84, 0x00, 0x03, 0xf5])   # trailing immediates
prog  = prog[:95]
```

**Expected:** output above.

### analysis: Step 8: Disassemble the program

With the instruction set from step 6 and the bytes from step 7, the program reads plainly: It is a keyed hash over the 16 state bytes, and sub_0037 is the same fmix32 that submit uses. In C: The three constants 0x53437277, 0x9E3779B9 and 0xD1B54A33 only ever exist as immediates inside that program. That is why none of the ARM64 gave them up.

Documented artifact:
0000: LDI    r0, 0x53437277        ; h = SEED
0006: LDI    r1, 0x00000000        ; i = 0
000C: LDLEN  r2                    ; n = len(input)
000E: JLT    r10016          ; while i 002D
0016: LDB    r3, r1                ;   b = input[i]
0019: XOR    r0, r3                ;   h ^= b
001C: ROTL   r0, 5                 ;   h = rotl(h, 5)
001F: ADDI   r0, 0x9E3779B9        ;   h += KADD
0025: CALL   sub_0037              ;   h = mix(h)
0028: INC    r1                    ;   i += 1
002A: JMP    ->000E
002D: XORI   r0, 0xD1B54A33        ; h ^= KFIN
0033: CALL   sub_0037              ; h = mix(h)
0036: HALT                         ; return h

0037: MOV r3,r0 ; SHR r3,16 ; XOR r0,r3     ; --- mix() ---
0040: MULI r0, 0x85EBCA6B                   ; murmur3 fmix32
0046: MOV r3,r0 ; SHR r3,13 ; XOR r0,r3
004F: MULI r0, 0xC2B2AE35
0055: MOV r3,r0 ; SHR r3,16 ; XOR r0,r3
005E: RET

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `mobile/Proofmark/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/mobile/Proofmark/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
