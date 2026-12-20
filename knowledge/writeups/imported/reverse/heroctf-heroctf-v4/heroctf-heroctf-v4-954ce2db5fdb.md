# Turing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B62B5216120760F`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Reverse/Turing/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Reverse/Turing/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

A strange character approaches you and whispers in your ear «Hey did you know that the mov instruction was Turing complete?». He then slips a USB stick with a strange binary on it into your pocket. Can you solve his riddle? Format : <REDACTED_FLAG> Author : SoEasY

## Concept

A strange character approaches you and whispers in your ear «Hey did you know that the mov instruction was Turing complete?». He then slips a USB stick with a strange binary on it into your pocket. Can you solve his riddle? Format : <REDACTED_FLAG> Author : SoEasY

## Objective

Reproduce the documented solution for Turing and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

radare2, git

## Phases

### analysis: Write up

This challenge was created with the movfuscator (see the git submodule in this folder). It's a pretty famous project and a guy has developped a demovfuscator project that you will also find in this directory. The first step was to compile this demovfuscator and for this, to me, there was 3 important steps: fix the code following this issue: https://github.com/kirschju/demovfuscator/pull/23/commits/f25b112e2aa1666594dff1c0a6df6d5ad5cd7ed0 Compile the keystone project to have the libs Compile the

```bash
./Turing_deobfuscated
usage: ./Turing_deobfuscated 
./Turing_deobfuscated 1234
[-] Nope.
./Turing_deobfuscated 1234 1234
usage: ./Turing_deobfuscated
```

### analysis: Write up (command 2)

This challenge was created with the movfuscator (see the git submodule in this folder). It's a pretty famous project and a guy has developped a demovfuscator project that you will also find in this directory. The first step was to compile this demovfuscator and for this, to me, there was 3 important steps: fix the code following this issue: https://github.com/kirschju/demovfuscator/pull/23/commits/f25b112e2aa1666594dff1c0a6df6d5ad5cd7ed0 Compile the keystone project to have the libs Compile the

```c
alu_x = R3;
  alu_y = 2;
  alu_t = 2;
```

### analysis: Write up (command 3)

This challenge was created with the movfuscator (see the git submodule in this folder). It's a pretty famous project and a guy has developped a demovfuscator project that you will also find in this directory. The first step was to compile this demovfuscator and for this, to me, there was 3 important steps: fix the code following this issue: https://github.com/kirschju/demovfuscator/pull/23/commits/f25b112e2aa1666594dff1c0a6df6d5ad5cd7ed0 Compile the keystone project to have the libs Compile the

```c
alu_x = R1;
alu_y = 'I';
alu_t = 'I';
```

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Reverse/Turing/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Reverse/Turing/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
