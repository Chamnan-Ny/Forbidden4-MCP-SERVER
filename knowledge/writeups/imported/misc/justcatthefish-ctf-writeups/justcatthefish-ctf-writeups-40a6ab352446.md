# Devil Hunter challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FA9A506E819993FA`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-11-12-SECCONQuals/DevilHunter/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/DevilHunter/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022 11 12 SECCONQuals
**Difficulty:** 

## Description

Decription: Clam Devil; Asari no Akuma Download: https://drive.google.com/file/d/1u02Rvm3UNyzRgQABExgc4GnFAjMvZqDj/view?usp=drivesdk

## Concept

Decription: Clam Devil; Asari no Akuma Download: https://drive.google.com/file/d/1u02Rvm3UNyzRgQABExgc4GnFAjMvZqDj/view?usp=drivesdk

## Objective

Reproduce the documented solution for Devil Hunter challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Tooling
- Analyzing the bytecode

## Tools

file

## Phases

### analysis: Tooling

We have a ClamAV bytecode file and we need to somehow disassemble it. ClamAV comes with a tool called clambc that can do just that. So naturally, the first thing to try is to use -printsrc. Unfortunately... Alright, -printbcir it is then. This generated a pretty long file. It can be found in bcir.txt.

Documented artifact:
$ clambc
 

                       Clam AntiVirus: Bytecode Testing Tool 0.105.1
           By The ClamAV Team: https://www.clamav.net/about.html#credits
           (C) 2022 Cisco Systems, Inc.

    clambc  [function] [param1 ...]

    --help                 -h         Show this help
    --version              -V         Show version
    --debug                           Show debug
    --force-interpreter    -f         Force using the interpreter instead of the JIT
    --trust-bytecode       -t         Trust loaded bytecode (default yes)
    --info                 -i         Print information about bytecode
    --printsrc             -p         Print bytecode source
    --printbcir            -c         Print IR of bytecode signature
    --input                -c         Input file to run the bytecode on
    --trace         -T         Set bytecode trace level 0..7 (default 7)
    --no-trace-showsource  -s         Don't show source line during tracing
    --statistics=bytecode             Collect and print bytecode execution statistics
    file                              File to test

**Caution**: You should NEVER run bytecode signatures from untrusted sou

**Expected:** $ clambc --printsrc flag.cbc
not so easy :P

### analysis: Analyzing the bytecode

I had trouble understanding this bytecode at first. Also, the constants are unfortunately not automatically extracted from the table and need to be manually referenced. I had copied over some of the constants over to the text file so that I don't get lost. To understand the meaning of the instruction I referenced the VM source code (https://github.com/Cisco-Talos/clamav/blob/317153435e3190cc997fdf032518c68d4408c35c/libclamav/bytecode_vm.c) and the decoding code in the parseBB function in bytecod

```text
def F1:
seek(7, 0);
for (int i = 0; i  0 and p3 == '}'
# bb4
assert not (read(p3, 1) > 0)
# bb5
for (int i = 0; i > (i * 8)) & 0xff;
  j = ((v9 ^ j) > 24);
}
return j
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-11-12-SECCONQuals/DevilHunter/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/DevilHunter/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
