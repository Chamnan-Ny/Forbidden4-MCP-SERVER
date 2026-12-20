# Secure Computing - Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10A7753A56A49597`
> Repository: project-sekai-ctf/sekaictf-2024
> Original path: reverse/secure-computing/solution/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/reverse/secure-computing/solution/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Sekaictf 2024
**Difficulty:** 

## Description

Secure Computing is is effectively a VM where the opcodes are implemented in the Windows kernel. Opening it shows a large list of only mov and syscall opcodes, indicating that this is either some weird version of the movfuscator, or something to do with syscalls. Exploring the actual thing quickly shows it's the second ;) There were two different intended approaches I designed this challenge for: Emulating the binary using a platform like qiling or unicorn, manually implementing the relevant parts of the syscalls invoked by the program. Pattern matching the syscall invocations by disassembling the binary, and reconstructing a lifted/more readable version of the binary. The first approach would leave you with a dynamic trace of the program; the second would give you a static version of the binary to work with. Both are equally valid approaches, and I think it is very much possible to solv

## Concept

Secure Computing is is effectively a VM where the opcodes are implemented in the Windows kernel. Opening it shows a large list of only mov and syscall opcodes, indicating that this is either some weird version of the movfuscator, or something to do with syscalls. Exploring the actual thing quickly shows it's the second ;) There were two different intended approaches I designed this challenge for: Emulating the binary using a platform like qiling or unicorn, manually implementing the relevant parts of the syscalls invoked by the program. Pattern matching the syscall invocations by disassembling the binary, and reconstructing a lifted/more readable version of the binary. The first approach would leave you with a dynamic trace of the program; the second would give you a static version of the binary to work with. Both are equally valid approaches, and I think it is very much possible to solv

## Objective

Reproduce the documented solution for Secure Computing - Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recovering The General Structure
- Identifying Individual Behavior
- Identifying Individual Behavior (command 2)
- Identifying Constants

## Tools

python, file

## Phases

### exploitation: Recovering The General Structure

Dumping out the general CFG of the entire program, and looking at the trace for certain instructions (particularly ZwReadVirtualMemory/ZwWriteVirtualMemory) reveals that some operation repeats exactly six times. The control flow graph of those sections is roughly identical between them. Inspecting the control flow of one of those sections reveals that the following pattern of "linear, half-branching, linear, full-branching" generally repeats itself: In total, this pattern seems to repeat 22 time

```python
for i in range(6):
    for j in range(22):
        # ...
```

**Expected:** reveals that some operation repeats exactly six times.

### analysis: Identifying Individual Behavior

Drilling down into one of the repeated sections reveals the following pattern repeating itself (this image was taken after static deobfuscation during my own test solve): Translating this into C reveals the following structure: Note that these constants are all powers of two, or powers of two - 1. Looking at its behavior in more detail, we can see that it is starting at the most significant bit (assuming it is a 16-bit value), conditionally doing something, then unsetting that bit. In this parti

```c
if (cur > 32767) {
  cur -= 32768;
  out += 64;
}
if (cur > 16383) {
  cur -= 16384;
  out += 32;
}
if (cur > 8191) {
  cur -= 8192;
  out += 16;
}
// ...
if (cur > 1) {
  cur -= 2;
  out += 256;
}
if (cur > 0) {
  cur -= 1;
  out += 128;
}
```

**Expected:** reveals the following structure: Note that these constants are all powers of two, or powers of two - 1.

### analysis: Identifying Individual Behavior (command 2)

Drilling down into one of the repeated sections reveals the following pattern repeating itself (this image was taken after static deobfuscation during my own test solve): Translating this into C reveals the following structure: Note that these constants are all powers of two, or powers of two - 1. Looking at its behavior in more detail, we can see that it is starting at the most significant bit (assuming it is a 16-bit value), conditionally doing something, then unsetting that bit. In this parti

```c
if ( v4  7 )
  {
    v75 += 8;
    LODWORD(qword_A00460) = 65528;
    v50 += 65528;
    dword_A00488 = v50;
    v51 = (unsigned __int16)v50;
  }
}
else
{
  LODWORD(qword_A00460) = 65528;
  v3 += 65528;
  dword_A00488 = v3;
  v4 = (unsigned __int16)v3;
  if ( v51 <= 7 )
  {
    LODWORD(qword_A00460) = 8;
    v75 += 8;
  }
  else
  {
    LODWORD(qword_A00460) = 65528;
    v50 += 65528;
    dword_A00488 = v50;
    v51 = (unsigned __int16)v50;
  }
}
```

**Expected:** reveals the following structure: Note that these constants are all powers of two, or powers of two - 1.

### analysis: Identifying Constants

Now that we know that the algorithm simply implements the Speck32/64 cipher on blocks of 4 characters, there are two approaches we could do: Figure out some sidechannel that leaks whether a single 4-character Speck encryption resulted in a valid answer, and bruteforce try all 4-character combinations until we find one that succeeds. Figure out the constants used in the Speck encryption and simply decrypting the target value for each block. Both are equally valid approaches, but for completeness

```c
if ( v33 <= 2047 ) // is the 11th bit mot set?
  {
    LODWORD(qword_A00860) = 2048;
    v9 += 2048; // set the bit in the output (i.e., the xor rhs has this bit set)
  }
  else
  {
    LODWORD(qword_A00860) = 2048;
    v33 -= 2048; // unset the bit in the input, don't set it in the output
  }
```

### flag_recovery: Obtaining the flag

If you perform all this analysis, you will obtain the following constants: Character indices [5, 9, 6, 15], Speck key [eb10, c518, f25d, 7d26], expected ciphertext [4b13, cf76] Character indices [3, 10, 12, 7], Speck key [299c, 5008, f7d, d59a], expected ciphertext [dca7, c558] Character indices [4, 16, 22, 11], Speck key [f32f, 6aef, 4905, 5fe6], expected ciphertext [9f86, 1482] Character indices [23, 21, 20, 8], Speck key [bd1f, 9cda, 68fc, d0a3], expected ciphertext [89e4, fa2a] Character ind

**Expected:** sy5c4ll_m3_m4yb3_2c94234

## Source

- Repository: `project-sekai-ctf/sekaictf-2024`
- Path: `reverse/secure-computing/solution/README.md`
- Commit: `e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244`
- URL: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/reverse/secure-computing/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
