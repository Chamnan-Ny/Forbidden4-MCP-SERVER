# easy serial

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD496FB53876304D`
> Repository: pwning/public-writeup
> Original path: codegate2018/easy_serial/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/easy_serial/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Codegate 2018
**Difficulty:** 

## Description

easy_serial is an unstripped ELF x64 binary that gives us the prompt: This is easily confirmed by running ./easy +RTS --info, which tells us that it was compiled with GHC 7.10.3. We then download gereeter's Haskell Decompiler, which analyzes elf binaries to recover a representation of the constructs that GHC compiled. After using the tool with python3 runner.py --inline-constructors ./easy, we obtain the following (after a list of many closures and constructors): We can see that the program essentially only has one real function, which was main. The first thing we notice is that the program reads your input into s1dZ_info_arg_0. This is then referenced by s1b5_info = splitOn $fEqChar (unpackCString# "#") s1dZ_info_arg_0, which we can correctly guess splits our input into strings separated by the character # and stores the result in the list s1b5_info. Familiarity with GHC tells us that t

## Concept

easy_serial is an unstripped ELF x64 binary that gives us the prompt: This is easily confirmed by running ./easy +RTS --info, which tells us that it was compiled with GHC 7.10.3. We then download gereeter's Haskell Decompiler, which analyzes elf binaries to recover a representation of the constructs that GHC compiled. After using the tool with python3 runner.py --inline-constructors ./easy, we obtain the following (after a list of many closures and constructors): We can see that the program essentially only has one real function, which was main. The first thing we notice is that the program reads your input into s1dZ_info_arg_0. This is then referenced by s1b5_info = splitOn $fEqChar (unpackCString# "#") s1dZ_info_arg_0, which we can correctly guess splits our input into strings separated by the character # and stores the result in the list s1b5_info. Familiarity with GHC tells us that t

## Objective

Reproduce the documented solution for easy serial and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- easy_serial - Reversing Challenge
- easy_serial - Reversing Challenge (command 2)
- easy_serial - Reversing Challenge (command 3)

## Tools

python, strings, file

## Phases

### analysis: easy_serial - Reversing Challenge

easy_serial is an unstripped ELF x64 binary that gives us the prompt: This is easily confirmed by running ./easy +RTS --info, which tells us that it was compiled with GHC 7.10.3. We then download gereeter's Haskell Decompiler, which analyzes elf binaries to recover a representation of the constructs that GHC compiled. After using the tool with python3 runner.py --inline-constructors ./easy, we obtain the following (after a list of many closures and constructors): We can see that the program esse

Documented artifact:
Input Serial Key >>>

**Expected:** gives us the prompt: This is easily confirmed by running .

### analysis: easy_serial - Reversing Challenge (command 2)

easy_serial is an unstripped ELF x64 binary that gives us the prompt: This is easily confirmed by running ./easy +RTS --info, which tells us that it was compiled with GHC 7.10.3. We then download gereeter's Haskell Decompiler, which analyzes elf binaries to recover a representation of the constructs that GHC compiled. After using the tool with python3 runner.py --inline-constructors ./easy, we obtain the following (after a list of many closures and constructors): We can see that the program esse

Documented artifact:
Main_main_closure = >> $fMonadIO
    (putStrLn (unpackCString# "Input Serial Key >>> "))
    (>>= $fMonadIO
        getLine
        (\s1dZ_info_arg_0 ->
            >> $fMonadIO
                (putStrLn (++ (unpackCString# "your serial key >>> ") (++ s1b7_info (++ (unpackCString# "_") (++ s1b9_info (++ (unpackCString# "_") s1bb_info))))))
                (case && (== $fEqInt (ord (!! s1b7_info (I# 0))) (I# 70)) (&& (== $fEqInt (ord (!! s1b7_info (I# 1))) (I# 108)) (&& (== $fEqInt (ord (!! s1b7_info (I# 2))) (I# 97)) (&& (== $fEqInt (ord (!! s1b7_info (I# 3))) (I# 103)) (&& (== $fEqInt (ord (!! s1b7_info (I# 4))) (I# 123)) (&& (== $fEqInt (ord (!! s1b7_info (I# 5))) (I# 83)) (&& (== $fEqInt (ord (!! s1b7_info (I# 6))) (I# 48)) (&& (== $fEqInt (ord (!! s1b7_info (I# 7))) (I# 109)) (&& (== $fEqInt (ord (!! s1b7_info (I# 8))) (I# 101)) (&& (== $fEqInt (ord (!! s1b7_info (I# 9))) (I# 48)) (&& (== $fEqInt (ord (!! s1b7_info (I# 10))) (I# 102)) (&& (== $fEqInt (ord (!!

**Expected:** gives us the prompt: This is easily confirmed by running .

### analysis: easy_serial - Reversing Challenge (command 3)

easy_serial is an unstripped ELF x64 binary that gives us the prompt: This is easily confirmed by running ./easy +RTS --info, which tells us that it was compiled with GHC 7.10.3. We then download gereeter's Haskell Decompiler, which analyzes elf binaries to recover a representation of the constructs that GHC compiled. After using the tool with python3 runner.py --inline-constructors ./easy, we obtain the following (after a list of many closures and constructors): We can see that the program esse

```python
matches1 = re.findall(r"\(ord \(!! s1b7_info \(I# \d+\)\)\) \(I# (\d+)\)", case1)
print(''.join(chr(int(m)) for m in matches1))
```

**Expected:** gives us the prompt: This is easily confirmed by running .

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2018/easy_serial/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/easy_serial/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
