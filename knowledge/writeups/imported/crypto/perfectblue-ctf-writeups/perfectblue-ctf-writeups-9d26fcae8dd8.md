# DotNet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10A7C90C0D0599DF`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/GoogleCTF-2020/dotnet/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/GoogleCTF-2020/dotnet/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2020
**Difficulty:** 

## Description

Public 2020 write-up for DotNet.

## Concept

Reproduce the documented solution for DotNet and recover the flag.

## Objective

Reproduce the documented solution for DotNet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, x64dbg, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
- `KVOT.FYRKANTIG` -> `NUFFRA` : does the custom fryantig_impl if not debugged, this basically does some preprocessing on the input including the base64 decode in `NativeGRUNDTAL_NORRVIKEN` then the xor and shuffle
- `KVOT.RIKTIG_OGLA` -> `GRANKULLA` : if NOT debugged , do the init. this is just the initializer shit but like neither of them do nothing
- `SOCKERBIT` -> `SPARSAM` : do `SPARSAM` and SKIP if not debugged. (if debugged do original thang, tricky). original one does the base64 shit but we do not need to do it if we are doing the native FRYANTIG because the native code does base64 in `NativeGRUNDTAL_NORRVIKEN`. so we don't wanna base64 decode it a second time. sparsam just does puts the chars into a list without any decoding
- `DAGSTORP` -> `FLARDFULL` : basically skip if not debugged. original one does the xor but since we already did the xor in the native fryantig we don't wanna xor twice, duh

Also it has anti-debug detection but this is actuall fake news because i just use ScyllaHide in x64dbg and CHECK ALL THE BOXES LMAO like an idiot, works fine

There is also native FFI to C++. The native part decodes then fucks up the input a bit (xor, shuffle, and some swaps), the

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
also while i was testing, i would breakpoint, insert my hypothesized flag contents into the string buffer in x64dbg, and make sure that it was correct, at each step i was undoing the transformations to make sure I would not make some error early on and waste 999 hours on debugging it.

### Tutorial: how to go follow the Native  C# FFI

It was really confusing how to get back and forth between the C++ and C#. To go from native thunks to C#, you go to the thunk in ida

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
Then this dword `600008Bh` is the MD entry id in c#. You can go to the corresponding c# code in dnSpy with "Go to MD Table Row", just put in 0x600008B

Then this will go to some tab like `139 - std.random_shuffle` in c#

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** To go from c# to native FFI basically go to that native function in dnSpy, it will tell you the file offset

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** then just go to this file offset in IDA. how did I figure it out? I got frustrated in dnSpy, so i debugged it in dnSpy, check Disassembly of the JIT to find the address of `GODDAG` in JIT, detach with dnSpy and reattach with x64dbg, then breakpoint the JITted `GODDAG` and follow it to the RVA in the main binary. that's how i noticed the correspondence in the dnSpy output and the actual RVA in the binary.

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/GoogleCTF-2020/dotnet/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/GoogleCTF-2020/dotnet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
