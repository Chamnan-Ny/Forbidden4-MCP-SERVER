# find flag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D10B60477AC8A5C`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-11-12-SECCONQuals/find flag/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/find%20flag/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022 11 12 SECCONQuals
**Difficulty:** 

## Description

In this challenge we received source code in python: The idea here was to raise a exception in check() function that won't be handled and printed by the function itself. This allows to pass if check: in finally statement because variable will be never initialized and this condition will always pass because reference to function is not None. Last step is to find an exception that can be raised by a user input that isn't expected by the function. This could be done by passing null-byte which would raise a ValueError exception. We created a small script which connects to the socket and send \x00\x0a which returns flag. The full exploit for this challenge can be found in the solve.py file.

## Concept

In this challenge we received source code in python: The idea here was to raise a exception in check() function that won't be handled and printed by the function itself. This allows to pass if check: in finally statement because variable will be never initialized and this condition will always pass because reference to function is not None. Last step is to find an exception that can be raised by a user input that isn't expected by the function. This could be done by passing null-byte which would raise a ValueError exception. We created a small script which connects to the socket and send \x00\x0a which returns flag. The full exploit for this challenge can be found in the solve.py file.

## Objective

Reproduce the documented solution for find flag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- find flag task
- Writeup
- Writeup (command 2)

## Tools

netcat, python, file

## Phases

### flag_recovery: find flag task

Description:

Documented artifact:
Where is the flag?

nc find-flag.seccon.games 10042

findflag.tar.gz 3b1c1ba8cf18a534d9569de94e3765ee53e2c705

### analysis: Writeup

In this challenge we received source code in python: The idea here was to raise a exception in check() function that won't be handled and printed by the function itself. This allows to pass if check: in finally statement because variable will be never initialized and this condition will always pass because reference to function is not None. Last step is to find an exception that can be raised by a user input that isn't expected by the function. This could be done by passing null-byte which would

```python
#!/usr/bin/env python3.9
import os

FLAG = os.getenv("FLAG", "<REDACTED_FLAG>").encode()

def check():
    try:
        filename = input("filename: ")
        if open(filename, "rb").read(len(FLAG)) == FLAG:
            return True
    except FileNotFoundError:
        print("[-] missing")
    except IsADirectoryError:
        print("[-] seems wrong")
    except PermissionError:
        print("[-] not mine")
    except OSError:
        print("[-] hurting my eyes")
    except KeyboardInterrupt:
        print("[-] gone")
    return False

if __name__ == '__main__':
    try:
        check = check()
    except:
        print("[-] something went wrong")
        exit(1)
    finally:
        if check:
            print("[+] congrats!")
            print(FLAG.decode())
```

**Expected:** returns flag.

### analysis: Writeup (command 2)

In this challenge we received source code in python: The idea here was to raise a exception in check() function that won't be handled and printed by the function itself. This allows to pass if check: in finally statement because variable will be never initialized and this condition will always pass because reference to function is not None. Last step is to find an exception that can be raised by a user input that isn't expected by the function. This could be done by passing null-byte which would

```bash
python .\solver.py
b'[-] something went wrong\n[+] congrats!\<REDACTED_FLAG>\n'
```

**Expected:** returns flag.

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-11-12-SECCONQuals/find flag/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/find%20flag/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
