# Wizkid

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-95B28A5365333A47`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/csaw-ctf-2019-quals/wizkid-350/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/csaw-ctf-2019-quals/wizkid-350/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for Wizkid.

## Concept

Reproduce the documented solution for Wizkid and recover the flag.

## Objective

Reproduce the documented solution for Wizkid and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
# All commands simulatenously in tmux windows
./afl/afl-fuzz -Q -i in -o out -M master -- ./wizkid
./afl/afl-fuzz -Q -i in -o out -S slave -- ./wizkid
python qsym/bin/run_qsym_afl.py -a slave -o out -n qsym ./wizkid
inotifywait -m master/queue -e create | while read path action file; do echo "New case: $file" ; cat "master/queue/$file"; ../wizkid &1; done;

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
./wizkid
Do you know the secret code?:
11*1*11191411111*111191*11111*111*1*11
Alright good job! now guess a number
3
wizkid: OOooooohh sooo close, you're almost there!!
CallStack (from HasCallStack):
  error, called at wizkid.hs:103:9 in main:Main
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
(ruD_info
    s3EW_info
    (unpackCString# "Alright good job! now guess a number")
    (\ruF_info_arg_0 -> + $fNumInt ruF_info_arg_0 ruF_info_arg_0) -- THE ASNWER OF THE SECOND STAGE IS THE DOUBLE OF THE ANSWER OF THE FIRST STAGE
    ruC_info
) (>> $fMonadIO 
    (ruD_info
        s3EX_info -- STAGE1 ANSWER PLUS ONE
        (unpackCString# "ok! now guess the next number")
        (\ruG_info_arg_0 -> + $fNumInt (+ $fNumInt ruG_info_arg_0 ruG_info_arg_0) ruG_info_arg_0) -- THE ASNWER OF THE SECOND STAGE IS THE TRIPLE OF THE ANSWER OF THE FIRST STAGE, PLUS ON
        ruC_info
    ) (ruD_info 
        (ruB_info (+ $fNumInt s3EX_info loc_7325432)) -- STAGE 1 ANSWER PLUS ONE PLUS ONE
        (unpackCString# "yes! last one ??")
        (\ruH_info_arg_0 -> + $fNumInt (+ $fNumInt (+ $fNumInt ruH_info_arg_0 ruH_info_arg_0) ruH_info_arg_0) ruH_info_arg_0) -- THE ASNWER OF THE SECOND STAGE IS FOUR TIMES OF THE ANSWER OF THE FIRST STAGE, PLUS TWO
        (>>= $fMonadIO (openFile (unpackCString# "./flag.txt") ReadMode) (\s3Bn_info_arg_0 -> >>= $fMonadIO (hGetContents s3Bn_info_arg_0) (\s3Bm_info_arg_0 -> >> $fMonadIO (print ($fShow[] $fShowChar) s3Bm_info_arg_0) (hClose s3Bn_info_arg_0))))

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
-- $ nc rev.chal.csaw.io 1002
-- Do you know the secret code?:
-- 11*1*11191411111*111191*11111*111*1*11
-- Alright good job! now guess a number
-- 371403488018579819126082
-- "keep going!"
-- ok! now guess the next number
-- 557105232027869728689126
-- "keep going!"
-- yes! last one ??
-- 742806976037159638252172
-- "<REDACTED_FLAG>\n"

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/csaw-ctf-2019-quals/wizkid-350/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/csaw-ctf-2019-quals/wizkid-350/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
