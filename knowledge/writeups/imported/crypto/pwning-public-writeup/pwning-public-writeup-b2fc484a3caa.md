# pyprot3ct

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05E0043A8F19A124`
> Repository: pwning/public-writeup
> Original path: codegate2019/pyprot3ct/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2019/pyprot3ct/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Codegate 2019
**Difficulty:** 

## Description

We are provided with an obfuscated python file and a simple wrapper that calls into it with code and flag. It returns true if the flag is correct, so we need to reverse the operations to determine the correct flag. From the obfuscated code and the fact we are provided a file called code, it is obvious that the obfuscated python implements a VM. We start by analyzing the functions that implement various opcodes and adding print statements based on their behavior, for example: Now when we run the wrapper, we get a trace that we can use to perform dynamic analysis without completely deobfuscating the python or building a real disassembler for the VM: As you can see from the trace, even the VM c

## Concept

We are provided with an obfuscated python file and a simple wrapper that calls into it with code and flag. It returns true if the flag is correct, so we need to reverse the operations to determine the correct flag. From the obfuscated code and the fact we are provided a file called code, it is obvious that the obfuscated python implements a VM. We start by analyzing the functions that implement various opcodes and adding print statements based on their behavior, for example: Now when we run the wrapper, we get a trace that we can use to perform dynamic analysis without completely deobfuscating the python or building a real disassembler for the VM: As you can see from the trace, even the VM c

## Objective

Reproduce the documented solution for pyprot3ct and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PyProt3ct
- PyProt3ct (command 2)
- PyProt3ct (command 3)

## Tools

python, file

## Phases

### analysis: PyProt3ct

We are provided with an obfuscated python file and a simple wrapper that calls into it with code and flag. It returns true if the flag is correct, so we need to reverse the operations to determine the correct flag. From the obfuscated code and the fact we are provided a file called code, it is obvious that the obfuscated python implements a VM. We start by analyzing the functions that implement various opcodes and adding print statements based on their behavior, for example: Now when we run the

Documented artifact:
OOOO0OOO0000O0000=O0OO0OOOOO0OOOOO0^OOO0OO000OOO0O0OO
    print 'xor [%s], %x, %x' % (mem_addr(O00O0OOO00O00OOO0), O0OO0OOOOO0OOOOO0, OOO0OO000OOO0O0OO)
    OOO00O0OO0000O000[O00O0OOO00O00OOO0]=OOOO0OOO0000O0000

**Expected:** add [k3070], 3031323334353600, 37
...
0x6433346450593237
d34dPY27

### analysis: PyProt3ct (command 2)

We are provided with an obfuscated python file and a simple wrapper that calls into it with code and flag. It returns true if the flag is correct, so we need to reverse the operations to determine the correct flag. From the obfuscated code and the fact we are provided a file called code, it is obvious that the obfuscated python implements a VM. We start by analyzing the functions that implement various opcodes and adding print statements based on their behavior, for example: Now when we run the

Documented artifact:
print 'call "%s", "%s"' % (OOO0OOO00O00O0OOO, O0O000O00O0O0000O)
    OO0OOOO000O00OOO0=eval(OOO0OOO00O00O0OOO)
    O00O0OO00000OOO0O=OO0OOOO000O00OOO0(O0O000O00O0O0000O)
    OO00OOO000OO00O0O[OOOOO0OO0OOOOO000]=O00O0OO00000OOO0O

**Expected:** add [k3070], 3031323334353600, 37
...
0x6433346450593237
d34dPY27

### analysis: PyProt3ct (command 3)

We are provided with an obfuscated python file and a simple wrapper that calls into it with code and flag. It returns true if the flag is correct, so we need to reverse the operations to determine the correct flag. From the obfuscated code and the fact we are provided a file called code, it is obvious that the obfuscated python implements a VM. We start by analyzing the functions that implement various opcodes and adding print statements based on their behavior, for example: Now when we run the

Documented artifact:
print 'beq %x, %x, %x' % (O0000O0OOO0O0OOOO, OO0O00OO0O0OO0000, OOO00OOOOO0000OO0)
    if OO0O00OO0O0OO0000==OOO00OOOOO0000OO0:
        OO000000OO0000000[O0OOO0OO0OOO00OO0]=O0000O0OOO0O0OOOO

**Expected:** add [k3070], 3031323334353600, 37
...
0x6433346450593237
d34dPY27

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2019/pyprot3ct/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2019/pyprot3ct/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
