# rev ip protection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1967C09E149FDB0C`
> Repository: pwn2winctf/challenges-2020
> Original path: rev-ip-protection/writeup.md
> Source: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/rev-ip-protection/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2020
**Difficulty:** 

## Description

If you try to compile stuff using a different build of bsc, it will complain about mismatch of standard library files: So we just use the supplied container. It may be useful to call bsc ourselves with custom command line options. One can build the container without the entry point by commenting out the ENTRYPOINT line in the Dockerfile, then:

## Concept

If you try to compile stuff using a different build of bsc, it will complain about mismatch of standard library files: So we just use the supplied container. It may be useful to call bsc ourselves with custom command line options. One can build the container without the entry point by commenting out the ENTRYPOINT line in the Dockerfile, then:

## Objective

Reproduce the documented solution for rev ip protection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Note about bsc
- Dump the bytecode
- Analyze the bytecode
- Solving the equation

## Tools

python, file, docker, gmpy2

## Phases

### analysis: Note about bsc

If you try to compile stuff using a different build of bsc, it will complain about mismatch of standard library files: So we just use the supplied container. It may be useful to call bsc ourselves with custom command line options. One can build the container without the entry point by commenting out the ENTRYPOINT line in the Dockerfile, then:

```bash
docker build -t ip-protection .
```

**Expected:** The package `Dut' was compiled using a different version of the file
`Prelude.bo' than what was found in the path.
Please recompile the affected packages in dependency order or with -u.

### exfiltration: Dump the bytecode

In the bsc repository at GitHub, one can read: Additional flags of use to developers can be displayed with the following command: $ bsc -help-hidden Amongst lots of undocumented options: If you try to use the -dbinary option, you realize it dumps the bytecode. You could also find this option by studying bsc's source code at GitHub.

```bash
docker run --rm ip-protection bsc -dbinary -verilog -cpp -Xcpp -DLICENSE_KEY=123 Tb.bs
```

**Expected:** Dump/kill after various passes:
[...]
-dinternal
-dbinary
-dfixup
[...]

### analysis: Analyze the bytecode

Looking for the string "invalid license key" at the dump, one finds the relevant excerpts of code: So the message is printed whenever (PrimBNot (PrimIntegerEQ (PrimIntegerRem (PrimIntegerAdd q (PrimIntegerMul k c2)) p) 2)) or, in alternate syntax, whenever (q + k*c2) % p != 2.

**Expected:** let p :: Prelude.Integer
            p =
              0xFC497367DE3520436E844080242730ACAF44F16C31AD45070F6E28455A2DA126F1242008E5D29624A0F47B2D28E9963A7CBFA75D
            -- IdProp: p[IdP_keep]
        in  let q :: Prelude.Integer
                q =
                  0xC68F4A48226124EB1D0FDDDCEACEC20253FDAD180D63BEB0057508A08ACF60EAF63E62FD6727C582A085D4227410364E4E755205
                -- IdProp: q[IdP_keep]
            in  let c1 :: Prelude.Integer
                    c1 =
                      0x6138C614261B2F71D9DC990CD6865F8A178994094349A7C4ED286D8D23E2862674C0589763725CDF1A08EF1DFBC89E703066A73C
                    -- IdProp: c1[IdP_keep]
                in  let c2 :: Prelude.Integer
                        c2 =
                          0x8AD2F15273E7933543E6761E3EA030650890F3233113D1DD04F43A30798A4EFFC8A7A3F9F05CC9290FC990841A9198423642C7EF
                        -- IdProp: c2[IdP_keep]

[...]

                                (PrimIf
                                   (_m

### analysis: Solving the equation

We can solve this equation by inverting c2, e.g. using Python with gmpy2: or just throw it at some CAS.

```python
In [1]: import gmpy2

In [2]: p=0xFC497367DE3520436E844080242730ACAF44F16C31AD45070F6E28455A2DA126F1242008E5D29624A0F47B2D28E9963A7CBFA75D
   ...:

In [3]: q=0xC68F4A48226124EB1D0FDDDCEACEC20253FDAD180D63BEB0057508A08ACF60EAF63E62FD6727C582A085D4227410364E4E755205
   ...:

In [4]: c2=0x8AD2F15273E7933543E6761E3EA030650890F3233113D1DD04F43A30798A4EFFC8A7A3F9F05CC9290FC990841A9198423642C7EF
   ...:

In [5]: ((2-q)*gmpy2.invert(c2,p))%p
Out[5]: mpz(2900588852888817522482663339711888485418294656850552706711080114546549830073)
```

### flag_recovery: Getting the flag

Now that you have the license key, just run the container's original entry point to print the flag.

```bash
docker run --rm ip-protection ./entrypoint.sh 2900588852888817522482663339711888485418294656850552706711080114546549830073
bsc -verilog -cpp -Xcpp -DLICENSE_KEY=2900588852888817522482663339711888485418294656850552706711080114546549830073 Tb.bs
Verilog file created: mkTb.v
bsc -verilog -e mkTb -o tb
Verilog binary file created: tb
./tb
CTF-<REDACTED_FLAG>
```

## Source

- Repository: `pwn2winctf/challenges-2020`
- Path: `rev-ip-protection/writeup.md`
- Commit: `7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c`
- URL: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/rev-ip-protection/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
