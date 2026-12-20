# Just The Check Please

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B83D86920A0AA0C9`
> Repository: justcatthefish/ctf-writeups
> Original path: 2023-04-14-PlaidCTF2023/rev_just_the_check/Readme.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/rev_just_the_check/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 04 14 PlaidCTF 2023
**Difficulty:** 

## Description

Ahoy, me matey! There be this program that be wantin’ a brawl, and a fine argument I shall give, standing tall! It claims to check the argument, but I get naught but fail; time and time again, it be driving me up the rail! I’ve tried inputs aplenty, but to no avail---most of the time, it quickly shouts fail! Can ye lend me a hand, me hearty, and give me an argument with flair, so I can show this program what a proper argument can bear?

## Concept

Ahoy, me matey! There be this program that be wantin’ a brawl, and a fine argument I shall give, standing tall! It claims to check the argument, but I get naught but fail; time and time again, it be driving me up the rail! I’ve tried inputs aplenty, but to no avail---most of the time, it quickly shouts fail! Can ye lend me a hand, me hearty, and give me an argument with flair, so I can show this program what a proper argument can bear?

## Objective

Reproduce the documented solution for Just The Check Please and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

z3

## Phases

### exploitation: Solution

Opening the binary in IDA tells us that we are dealing with Rust binary: The core of the program is located in sub_9210() function which has ~7000 lines after decompilation, so there is a lot of code to analyze... After quick analysis it turned out that the binary expects a word passed as first command line argument, and it should be 16 characters long. Found that by tracing the return value of the following instruction: At this point I was curious if binary is doing early exiting if input does

```c
result = sub_178A0(&memptr, &v25);
  v6 = (const char *)memptr;
  if ( !memptr )
  {
    v6 = "Index out of bounds()/rustc/9eb3afe9ebe9c7d2b84b71002d44f4a0edac95e0/library/core/src/str/pattern.rs";
    v7 = 0LL;
    goto LABEL_9;
  }
```

**Expected:** [('T', 30668100), ('e', 30170435), ('i', 30170430), ('8', 30170409), ('6', 30170407), ('\n', 30170377), (':', 30170255), ('y', 30170249), ('a', 30170191), ('+', 30170154), ('A', 30170145), ('n', 30170099), ('K', 30170080), ('O', 30170076), ('P', 30170068), ('x', 30170039), ('F', 30170037), (']', 30170027), ('(', 30170025), ('b', 30170015), ('Z', 30170010), ('u', 30169966), ('%', 30169959), ('Q', 30169948), ('V', 30169948), ('v', 30169932), ('g', 30169925), ('}', 30169918), ('W', 30169912), (',', 30169900), ('c', 30169885), ('X', 30169842), ('M', 30169840), ('7', 30169837), ('I', 30169835), ('D', 30169827), ('r', 30169824), ('1', 30169822), ('o', 30169812), ('f', 30169811), ('U', 30169809), ('k', 30169805), ('#', 30169795), ('B', 30169793), ('s', 30169786), ('\x0c', 30169782), ('~', 30169777), ('^', 30169758), ('|', 30169756), ('.', 30169751), ('=', 30169747), ('w', 30169742), ('?', 30169737), ('\r', 30169732), ('/', 30169731), ('S', 30169727), ('L', 30169726), ('\x0b', 30169716), ('m',

### exploitation: Solution (command 2)

Opening the binary in IDA tells us that we are dealing with Rust binary: The core of the program is located in sub_9210() function which has ~7000 lines after decompilation, so there is a lot of code to analyze... After quick analysis it turned out that the binary expects a word passed as first command line argument, and it should be 16 characters long. Found that by tracing the return value of the following instruction: At this point I was curious if binary is doing early exiting if input does

```c
.text:000000000000930B                 mov     rax, qword ptr [rsp+2B8h+fd]
.text:0000000000009313                 mov     r12, [rax+r13*8]
.text:0000000000009317                 mov     rdi, r12        ; s
.text:000000000000931A                 call    cs:strlen_ptr
```

**Expected:** [('T', 30668100), ('e', 30170435), ('i', 30170430), ('8', 30170409), ('6', 30170407), ('\n', 30170377), (':', 30170255), ('y', 30170249), ('a', 30170191), ('+', 30170154), ('A', 30170145), ('n', 30170099), ('K', 30170080), ('O', 30170076), ('P', 30170068), ('x', 30170039), ('F', 30170037), (']', 30170027), ('(', 30170025), ('b', 30170015), ('Z', 30170010), ('u', 30169966), ('%', 30169959), ('Q', 30169948), ('V', 30169948), ('v', 30169932), ('g', 30169925), ('}', 30169918), ('W', 30169912), (',', 30169900), ('c', 30169885), ('X', 30169842), ('M', 30169840), ('7', 30169837), ('I', 30169835), ('D', 30169827), ('r', 30169824), ('1', 30169822), ('o', 30169812), ('f', 30169811), ('U', 30169809), ('k', 30169805), ('#', 30169795), ('B', 30169793), ('s', 30169786), ('\x0c', 30169782), ('~', 30169777), ('^', 30169758), ('|', 30169756), ('.', 30169751), ('=', 30169747), ('w', 30169742), ('?', 30169737), ('\r', 30169732), ('/', 30169731), ('S', 30169727), ('L', 30169726), ('\x0b', 30169716), ('m',

### exploitation: Solution (command 3)

Opening the binary in IDA tells us that we are dealing with Rust binary: The core of the program is located in sub_9210() function which has ~7000 lines after decompilation, so there is a lot of code to analyze... After quick analysis it turned out that the binary expects a word passed as first command line argument, and it should be 16 characters long. Found that by tracing the return value of the following instruction: At this point I was curious if binary is doing early exiting if input does

```py
import string
from subprocess import check_output
import subprocess

def get_instr_cnt(word):
    try:
        output = check_output(f'LC_ALL=C perf stat -e instructions:u ./check "{word}"', shell=True, stderr=subprocess.STDOUT)
    except Exception as e:
        o = e.output.decode()
        try:
            instr = next(filter(lambda line: 'instructions:u' in line, o.splitlines())).split('instructions')[0].strip().replace(' ', '')
            instr = int(instr)
            # print(instr, word.encode())
            return instr
        except Exception as e2: pass
    
    return 0

stats = {}
for c in string.printable:
    stats[c] = get_instr_cnt(c * 16)

instr_sort = sorted(stats.items(), key=lambda t: t[1], reverse=True)
print(instr_sort)
```

**Expected:** [('T', 30668100), ('e', 30170435), ('i', 30170430), ('8', 30170409), ('6', 30170407), ('\n', 30170377), (':', 30170255), ('y', 30170249), ('a', 30170191), ('+', 30170154), ('A', 30170145), ('n', 30170099), ('K', 30170080), ('O', 30170076), ('P', 30170068), ('x', 30170039), ('F', 30170037), (']', 30170027), ('(', 30170025), ('b', 30170015), ('Z', 30170010), ('u', 30169966), ('%', 30169959), ('Q', 30169948), ('V', 30169948), ('v', 30169932), ('g', 30169925), ('}', 30169918), ('W', 30169912), (',', 30169900), ('c', 30169885), ('X', 30169842), ('M', 30169840), ('7', 30169837), ('I', 30169835), ('D', 30169827), ('r', 30169824), ('1', 30169822), ('o', 30169812), ('f', 30169811), ('U', 30169809), ('k', 30169805), ('#', 30169795), ('B', 30169793), ('s', 30169786), ('\x0c', 30169782), ('~', 30169777), ('^', 30169758), ('|', 30169756), ('.', 30169751), ('=', 30169747), ('w', 30169742), ('?', 30169737), ('\r', 30169732), ('/', 30169731), ('S', 30169727), ('L', 30169726), ('\x0b', 30169716), ('m',

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2023-04-14-PlaidCTF2023/rev_just_the_check/Readme.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/rev_just_the_check/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
