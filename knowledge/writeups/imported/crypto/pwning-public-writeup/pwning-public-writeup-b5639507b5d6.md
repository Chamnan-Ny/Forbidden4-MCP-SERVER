# pirate danbi (1000pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-70896A84B0A7AF5E`
> Repository: pwning/public-writeup
> Original path: codegate2015/rev1000-pirate_danbi/writeup.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2015/rev1000-pirate_danbi/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Codegate 2015
**Difficulty:** 

## Description

The basic flow of main is it reads in *danbi_key*, then reads in commands which are 3 bytes (1 byte cmd, 2 bytes big endian length of data) followed by data. Looking at the available commands, we see a command (0x401348) that will execute a script that we provide if we are able to set the *authenticated* flag (0x6030EC). The *authenticated* flag is set by *check_flag* command (0x4012B0) which compares a buffer to the string YO\_DANBI\_CREW\_IN\_THE\_HOUSE.. The *password* buffer is initialized in another command (0x400EDB) which implements a basic decryption function using *danbi_key* as the key and the command data as the ciphertext. The steps of the decryption algorithm are: XOR key with l

## Concept

The basic flow of main is it reads in *danbi_key*, then reads in commands which are 3 bytes (1 byte cmd, 2 bytes big endian length of data) followed by data. Looking at the available commands, we see a command (0x401348) that will execute a script that we provide if we are able to set the *authenticated* flag (0x6030EC). The *authenticated* flag is set by *check_flag* command (0x4012B0) which compares a buffer to the string YO\_DANBI\_CREW\_IN\_THE\_HOUSE.. The *password* buffer is initialized in another command (0x400EDB) which implements a basic decryption function using *danbi_key* as the key and the command data as the ciphertext. The steps of the decryption algorithm are: XOR key with l

## Objective

Reproduce the documented solution for pirate danbi (1000pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

The basic flow of main is it reads in *danbi_key*, then reads in commands which are 3 bytes (1 byte cmd, 2 bytes big endian length of data) followed by data. Looking at the available commands, we see a command (0x401348) that will execute a script that we provide if we are able to set the *authenticated* flag (0x6030EC). The *authenticated* flag is set by *check_flag* command (0x4012B0) which compares a buffer to the string YO\_DANBI\_CREW\_IN\_THE\_HOUSE.. The *password* buffer is initialized i

**Expected:** \xeb\x22\x42\x8f\x7f\xff\xf9\x0a
...
\xd6\x59\x67\x3f\x80\x9c\xb3\x3f\xb8\x74\x7a\x8a\x42\xd3\xfa\x00\xcc\x55\x6a\x3c\x9a\xb3\xaa\x44\xb8\x67\x6c\x8a\x7a\xfa\xfc\x0f

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2015/rev1000-pirate_danbi/writeup.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2015/rev1000-pirate_danbi/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
