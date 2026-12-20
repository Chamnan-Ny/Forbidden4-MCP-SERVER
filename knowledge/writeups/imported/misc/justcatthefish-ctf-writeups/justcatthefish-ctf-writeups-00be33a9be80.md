# qrackv

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73F39081AEB9EC36`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/re_qrackv.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/re_qrackv.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

Public 2024 11 23 seccon quals 13 write-up for qrackv.

## Concept

Public 2024 11 23 seccon quals 13 write-up for qrackv.

## Objective

Reproduce the documented solution for qrackv and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, ghidra, dig

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** In order to understand the validation, we need to dig into qemu binary, to explore what these instructions resolve to when emulated. After some binary patching with random qemu binaries did not yield much results in uncovering the added functionality, we noticed that qemu provided does have a capability of dumping the code which is a result of its jit execution. 

After executing `qemu-riscv64 -jitdump  qrackv` with some sane input, we get a file which turns out to be in jitdump format. The format is documented in the linux source: https://github.com/torvalds/linux/blob/master/tools/perf/Documentation/jitdump-specification.txt, and quickly we can write a simple parser to extract the parts of the code we need.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** The jit of the part of the binary that we are interested in start at risc-v address of `0x1064c`, so we can dump the code corresponding to that emulation chunk to a file and load it in ghidra (we also get a rellocation address from jitdump file). 

After fair amount of analysis of the code, two of the custom instructions are equivalent to following rust code:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** Here, `c1` accepts an arguemnt in `a5` register, while `c2` accepts one in the `a4` and `a5`. Effectively, the validation part performs operation equivalent to calling `c1(c2(c1(a5), a5))`.

The last custom instructions is a little bit trickier, since it calls a functions which lives outside of jited code. We were able to locate it statically by searching for a bytes that result from encoding the first chunk of an input, since we knew these are passing the validation. We found a snipped that uses some sort of random number generator to find the adressess of chunks with which encoded flag is compared. Python equivalent goes like this:

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Now, to wrap this up, we need to find the blocks in memory corresponding to these addresses, brute-force the inputs that gives these values (using previous rust code), and compile all of the together to give us the final answer:

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
`<REDACTED_FLAG>`

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/re_qrackv.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/re_qrackv.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
