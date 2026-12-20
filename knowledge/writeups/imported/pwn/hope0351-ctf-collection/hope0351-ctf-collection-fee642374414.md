# Ret2libc ( return to libc attack )

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E51BC06EF50CFEFE`
> Repository: Hope0351/CTF-collection
> Original path: 01-pwn/archives/PwnLand/BufferOverflows/ret2libc/32bit/ret2libc-no-aslr.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/BufferOverflows/ret2libc/32bit/ret2libc-no-aslr.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** CTF Collection
**Difficulty:** 

## Description

Public ctf collection write-up for Ret2libc ( return to libc attack ).

## Concept

Public ctf collection write-up for Ret2libc ( return to libc attack ).

## Objective

Reproduce the documented solution for Ret2libc ( return to libc attack ) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools, gdb, checksec, strings, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
----------------------------------------------------
| padding to EIP | address of the win function     |
----------------------------------------------------

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
--------------------------------------------------------------------------
| padding to EIP | function from libc.so.6 | dummy ret | args1.....argsN |
--------------------------------------------------------------------------

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
#include 
#include 
#include 

int vulnerable() {
	printf("> ");
	fflush(stdout);

	char buffer[128];
	read(STDIN_FILENO, &buffer[0], 512);
}

int main(int argc, char** argv) {
	vulnerable();

	return EXIT_SUCCESS;
}```

Compiling it with:
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** `NX Enabled` which means we can't just throw in the shellcode and make it executable, hence spawning a shell. Disabling the `ASLR`:-

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** ### Finding Offset to `EIP`

Now, everything is good, let's check the offset for EIP:-

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
### Finding Address of `system` and `/bin/sh`

The offset for `EIP` Is 140. Now, let's see how our payload is going to be, since we basically want to do `system("/bin/sh")`, all we have to do is get the address of `system` and `/bin/sh`. 

Let's find out the address:-

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `01-pwn/archives/PwnLand/BufferOverflows/ret2libc/32bit/ret2libc-no-aslr.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/BufferOverflows/ret2libc/32bit/ret2libc-no-aslr.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
