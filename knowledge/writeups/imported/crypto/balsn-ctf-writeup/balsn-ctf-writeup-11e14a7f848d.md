# Dragon CTF 2021

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E7E9D89F4C7499BD`
> Repository: balsn/ctf_writeup
> Original path: 20211127-dragonctf2021/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20211127-dragonctf2021/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 20211127 Dragonctf 2021
**Difficulty:** 

## Description

bookgin We got firstblood of this challenge! If the charater we guessed is correct, zlib compressed size will remain the same. !/usr/bin/env python3 import socket import string chars = string.ascii_uppercase + 'grn{}' def get_zlib(res): for l in res.decode().splitlines(): if 'zlib' in l: return int(l.strip().rpartition(' ')[-1]) assert False def guess_with_prefix(flag): if len(flag) == 25: print(flag) import random random.seed(0) l = [i for i in range(25)] random.shuffle(l) print(l) new_l = [None for _ in range(25)] for src, dst in enumerate(l): new_l[dst] = flag[src] print(''.join(new_l)) <REDACTED_FLAG> exit(0) print('guess prefix ' + repr(flag)) gz2cs = {} for c in chars: print(

## Concept

bookgin We got firstblood of this challenge! If the charater we guessed is correct, zlib compressed size will remain the same. !/usr/bin/env python3 import socket import string chars = string.ascii_uppercase + 'grn{}' def get_zlib(res): for l in res.decode().splitlines(): if 'zlib' in l: return int(l.strip().rpartition(' ')[-1]) assert False def guess_with_prefix(flag): if len(flag) == 25: print(flag) import random random.seed(0) l = [i for i in range(25)] random.shuffle(l) print(l) new_l = [None for _ in range(25)] for src, dst in enumerate(l): new_l[dst] = flag[src] print(''.join(new_l)) <REDACTED_FLAG> exit(0) print('guess prefix ' + repr(flag)) gz2cs = {} for c in chars: print(

## Objective

Reproduce the documented solution for Dragon CTF 2021 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Compress The Flag

## Tools

python, file

## Phases

### flag_recovery: Compress The Flag

bookgin We got firstblood of this challenge! If the charater we guessed is correct, zlib compressed size will remain the same. !/usr/bin/env python3 import socket import string chars = string.ascii_uppercase + 'grn{}' def get_zlib(res): for l in res.decode().splitlines(): if 'zlib' in l: return int(l.strip().rpartition(' ')[-1]) assert False def guess_with_prefix(flag): if len(flag) == 25: print(flag) import random random.seed(0) l = [i for i in range(25)] random.shuffle(l) print(l) new_l = [Non

Documented artifact:
### CTF Gateway Interface

> written by bookgin, solved by ginoah

In the session file, though we can run it through `/cgi-bin/session_`, but the content is a SHA256 hash which cannot be easily controlled.

Fortunately, in order to get the flag, we just need to run `./x`. Therefore, we can brute-force the hash to make the start of the hash become *shebang* `#!x\n`.

Brute-force 4 bytes in SHA256 is doable.

**Expected:** return int(l.

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20211127-dragonctf2021/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20211127-dragonctf2021/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
