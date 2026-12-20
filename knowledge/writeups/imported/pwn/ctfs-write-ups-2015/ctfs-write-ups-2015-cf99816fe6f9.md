# VolgaCTF Quals CTF 2015: database

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-072BF5C5B2E92AF9`
> Repository: ctfs/write-ups-2015
> Original path: volgactf-quals-2015/pwn/database/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/pwn/database/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Volgactf Quals 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups: First, we apply file on the given binary to find out what we are dealing with: x86 Linux, not stripped ELF. After running the binary, we can connect to it using nc with the specified port: Ok so the usual help does not give us any further information. Time to look at strings, functions, libraries and other information of this binary by using radare2 (Here is a good cheatsheet)! You can also use a hexeditor e.g. hexedit and find argument and other real strings compact in the data segment of the binary: You have to manually find the start of the data segment either by just having a closer look at the binary (usually the .data or .rodata seg

## Concept

by polym This writeup is based on following writeups: First, we apply file on the given binary to find out what we are dealing with: x86 Linux, not stripped ELF. After running the binary, we can connect to it using nc with the specified port: Ok so the usual help does not give us any further information. Time to look at strings, functions, libraries and other information of this binary by using radare2 (Here is a good cheatsheet)! You can also use a hexeditor e.g. hexedit and find argument and other real strings compact in the data segment of the binary: You have to manually find the start of the data segment either by just having a closer look at the binary (usually the .data or .rodata seg

## Objective

Reproduce the documented solution for VolgaCTF Quals CTF 2015: database and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, gdb, objdump, strings, file, radare2

## Phases

### analysis: Write-up

by polym This writeup is based on following writeups: First, we apply file on the given binary to find out what we are dealing with: x86 Linux, not stripped ELF. After running the binary, we can connect to it using nc with the specified port: Ok so the usual help does not give us any further information. Time to look at strings, functions, libraries and other information of this binary by using radare2 (Here is a good cheatsheet)! You can also use a hexeditor e.g. hexedit and find argument and o

```bash
file database
database: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=d9a1acedc81f211feef5289d2cb05effd06d4a34, not stripped
```

**Expected:** [0x00401010]> is
[Symbols]
addr=0x00602e00 off=0x00202e00 ord=028 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__JCR_LIST__
addr=0x00401040 off=0x00001040 ord=029 fwd=NONE sz=0 bind=LOCAL type=FUNC name=deregister_tm_clones
addr=0x00401070 off=0x00001070 ord=030 fwd=NONE sz=0 bind=LOCAL type=FUNC name=register_tm_clones
addr=0x004010b0 off=0x000010b0 ord=031 fwd=NONE sz=0 bind=LOCAL type=FUNC name=__do_global_dtors_aux
addr=0x006031b0 off=0x002031b0 ord=032 fwd=NONE sz=1 bind=LOCAL type=OBJECT name=completed.6972
addr=0x00602df8 off=0x00202df8 ord=033 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__do_global_dtors_aux_fini_array_entry
addr=0x004010d0 off=0x000010d0 ord=034 fwd=NONE sz=0 bind=LOCAL type=FUNC name=frame_dummy
addr=0x00602df0 off=0x00202df0 ord=035 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__frame_dummy_init_array_entry
addr=0x00402658 off=0x00002658 ord=038 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__FRAME_END__
addr=0x00602e00 off=0x00202e00 ord=039 fwd=NONE sz=0 bind=LOCAL ty

### analysis: Write-up (command 2)

by polym This writeup is based on following writeups: First, we apply file on the given binary to find out what we are dealing with: x86 Linux, not stripped ELF. After running the binary, we can connect to it using nc with the specified port: Ok so the usual help does not give us any further information. Time to look at strings, functions, libraries and other information of this binary by using radare2 (Here is a good cheatsheet)! You can also use a hexeditor e.g. hexedit and find argument and o

```bash
./database
Usage: database port
./database 7777
[...]
# On another terminal:
nc localhost 7777
>> help
Unknown command or incorrect number of parameteres.
^C
```

**Expected:** [0x00401010]> is
[Symbols]
addr=0x00602e00 off=0x00202e00 ord=028 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__JCR_LIST__
addr=0x00401040 off=0x00001040 ord=029 fwd=NONE sz=0 bind=LOCAL type=FUNC name=deregister_tm_clones
addr=0x00401070 off=0x00001070 ord=030 fwd=NONE sz=0 bind=LOCAL type=FUNC name=register_tm_clones
addr=0x004010b0 off=0x000010b0 ord=031 fwd=NONE sz=0 bind=LOCAL type=FUNC name=__do_global_dtors_aux
addr=0x006031b0 off=0x002031b0 ord=032 fwd=NONE sz=1 bind=LOCAL type=OBJECT name=completed.6972
addr=0x00602df8 off=0x00202df8 ord=033 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__do_global_dtors_aux_fini_array_entry
addr=0x004010d0 off=0x000010d0 ord=034 fwd=NONE sz=0 bind=LOCAL type=FUNC name=frame_dummy
addr=0x00602df0 off=0x00202df0 ord=035 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__frame_dummy_init_array_entry
addr=0x00402658 off=0x00002658 ord=038 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__FRAME_END__
addr=0x00602e00 off=0x00202e00 ord=039 fwd=NONE sz=0 bind=LOCAL ty

### analysis: Write-up (command 3)

by polym This writeup is based on following writeups: First, we apply file on the given binary to find out what we are dealing with: x86 Linux, not stripped ELF. After running the binary, we can connect to it using nc with the specified port: Ok so the usual help does not give us any further information. Time to look at strings, functions, libraries and other information of this binary by using radare2 (Here is a good cheatsheet)! You can also use a hexeditor e.g. hexedit and find argument and o

```bash
radare2 ./database
[0x00401010]> iz
[strings]
addr=0x00402038 off=0x00002038 ordinal=000 sz=4 section=.rodata string=
addr=0x00402040 off=0x00002040 ordinal=001 sz=52 section=.rodata string=Unknowncommandorincorrectnumberofparameteres.
addr=0x00402078 off=0x00002078 ordinal=002 sz=47 section=.rodata string=Thiscommandisprohibitedtononadminusers.
addr=0x004020a8 off=0x000020a8 ordinal=003 sz=31 section=.rodata string=Targetuserisnotregistered.
addr=0x004020c8 off=0x000020c8 ordinal=004 sz=27 section=.rodata string=Thepasswordisincorrect.
addr=0x004020e4 off=0x000020e4 ordinal=005 sz=29 section=.rodata string=Thisuserisalreadyexists.
addr=0x00402102 off=0x00002102 ordinal=006 sz=29 section=.rodata string=Youmustbeloggedinfirst
addr=0x00402120 off=0x00002120 ordinal=007 sz=44 section=.rodata string=Thereisnospecificinfoforcurrentuser.
addr=0x00402150 off=0x00002150 ordinal=008 sz=46 section=.rodata string=Youhavetospecifyusersnameandpassword.
addr=0x00402180 off=0x00002180 ordinal=009 sz=41 section=.rodata string=Youhavetospecifycorrectusersinfo.
addr=0x004021aa off=0x000021aa ordinal=010 sz=28 section=.rodata string=Youarenotevenloggedin
addr=0x004021c8 off=0x000021c8 ordinal=011 sz=7 section=.rodata string=adminr
addr=0x004021cf off=0x000021cf ordinal=012 sz=9 section=.rodata string=flag.txt
addr=0x004021d8 off=0x000021d8 ordinal=013 sz=8 section=.rodata string=ss
addr=0x004021e1 off=0x000021e1 ordinal=014 sz=12 section=.rodata string=Youares.
addr=0x004021ee off=0x000021ee ordinal=015 sz=18 section=.rodata string=Newuserarrived
addr=0x00402200 off=0x00002200 ordinal=016 sz=22 section=.rodata string=Failedtoreadsocket
addr=0x00402217 off=0x00002217 ordinal=017 sz=25 section=.rodata string=dfdUserrequests.
addr=0x00402231 off=0x00002231 ordinal=018 sz=9 section=.rodata string=get_flag
addr=0x0040223a off=0x0000223a ordinal=019 sz=7 section=.rodata string=whoami
addr=0x00402241 off=0x00002241 ordinal=020 sz=6 section=.rodata string=login
addr=0x00402247 off=0x00002247 ordinal=021 sz=9 section=.rodata string=register
addr=0x00402250 off=0x00002250 ordinal=022 sz=5 section=.rodata string=exit
addr=0x00402255 off=0x00002255 ordinal=023 sz=9 section=.rodata string=get_info
addr=0x0040225e off=0x0000225e ordinal=024 sz=9 section=.rodata string=set_info
addr=0x00402267 off=0x00002267 ordinal=025 sz=7 section=.rodata string=logout
addr=0x0040226e off=0x0000226e ordinal=026 sz=28 section=.rodata string=Userwithfddhasleft.
addr=0x0040228b off=0x0000228b ordinal=027 sz=21 section=.rodata string=Usagedatabaseport
addr=0x004022a0 off=0x000022a0 ordinal=028 sz=13 section=.rodata string=password.txt
addr=0x004022b0 off=0x000022b0 ordinal=029 sz=37 section=.rodata string=Failedtoopenadminspasswordfile
addr=0x004022d6 off=0x000022d6 ordinal=030 sz=25 section=.rodata string=Failedtoacquiresocket
addr=0x004022f0 off=0x000022f0 ordinal=031 sz=28 section=.rodata string=Setsockoptfunctionfailed.
addr=0x0040230d off=0x0000230d ordinal=032 sz=23 section=.rodata string=Una
```

**Expected:** [0x00401010]> is
[Symbols]
addr=0x00602e00 off=0x00202e00 ord=028 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__JCR_LIST__
addr=0x00401040 off=0x00001040 ord=029 fwd=NONE sz=0 bind=LOCAL type=FUNC name=deregister_tm_clones
addr=0x00401070 off=0x00001070 ord=030 fwd=NONE sz=0 bind=LOCAL type=FUNC name=register_tm_clones
addr=0x004010b0 off=0x000010b0 ord=031 fwd=NONE sz=0 bind=LOCAL type=FUNC name=__do_global_dtors_aux
addr=0x006031b0 off=0x002031b0 ord=032 fwd=NONE sz=1 bind=LOCAL type=OBJECT name=completed.6972
addr=0x00602df8 off=0x00202df8 ord=033 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__do_global_dtors_aux_fini_array_entry
addr=0x004010d0 off=0x000010d0 ord=034 fwd=NONE sz=0 bind=LOCAL type=FUNC name=frame_dummy
addr=0x00602df0 off=0x00202df0 ord=035 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__frame_dummy_init_array_entry
addr=0x00402658 off=0x00002658 ord=038 fwd=NONE sz=0 bind=LOCAL type=OBJECT name=__FRAME_END__
addr=0x00602e00 off=0x00202e00 ord=039 fwd=NONE sz=0 bind=LOCAL ty

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `volgactf-quals-2015/pwn/database/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/pwn/database/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
