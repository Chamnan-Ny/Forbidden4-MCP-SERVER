# ASIS Cyber Security Contest Finals 2014: Lion Cub

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E389D4FEBA643677`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/lion-cub/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/lion-cub/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc lion-cub unxz lion-cub Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The ASIS CTF organizers sure like compressing files… Running the simple executable results in an error: Let’s use ltrace to see what goes wrong (with the -C option to decode/demangle C++ function names): It’s trying to open a file. Let’s use strace to monitor system calls and see which file that is: Aha! So it’s reading the flag file and then doing stuff with it. We create a flag file ourselves with random content. When now running the file, no error message sho

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc lion-cub unxz lion-cub Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The ASIS CTF organizers sure like compressing files… Running the simple executable results in an error: Let’s use ltrace to see what goes wrong (with the -C option to decode/demangle C++ function names): It’s trying to open a file. Let’s use strace to monitor system calls and see which file that is: Aha! So it’s reading the flag file and then doing stuff with it. We create a flag file ourselves with random content. When now running the file, no error message sho

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Lion Cub and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, ltrace, strace

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc lion-cub unxz lion-cub Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The ASIS CTF organizers sure like compressing files… Running the simple executable results in an error: Let’s use ltrace to see what goes wrong (with the -C option to decode/demangle C++ function names): It’s trying to open a file. Let’s use strace to monitor system

```bash
file simple_f0455e55c1d236a28387d04d5a8672ad
simple_f0455e55c1d236a28387d04d5a8672ad: xz compressed data
```

**Expected:** 1f8b0808928d2f540003666c61672e706e67000192016dfe89504e470d0a
1a0a0000000d494844520000006f0000006f0103000000d80b0c23000000
06504c5445000000ffffffa5d99fdd0000000274524e53ffffc8b5dfc700
0000097048597300000b1200000b1201d2dd7efc0000012449444154388d
d5d431ae84201006e079b1a0d30b90cc35e8b8925e40e5027a253aae41e2
05b0a320ce1bb2bbef651b87668b25167e0501867f007a1bf01d4c004be8
76af0150e449650a71087aa1067afee9762aa36ae2a8746f7523674bbb2f
4de4250c12fd6ff2867cde2968fefe8e7f431e17943af155d81b26d06068
b3dd661a68d005987cfc219997e23b8ab3c24bc9a4808e3acab4da065204
a541e166506402e4592ec71148e499cbe0f914b42a99c91eb59221824591
e4613475b9dd93c804e4087a13472bf3ac05e7781f6b0b0326551be77147
02b35e38540a0064f2481c6fc2d3cbe4c472bc5dd613c9e45e98a10c19cf
576bdc915b9213cbbb524d9c88d73ab667ad44d667e419957b72ffdace79
bc8ccc47fff696eb2ff3734feea7f80bb686232e7a493424000000004945
4e44ae426082fb73fb8e92010000

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc lion-cub unxz lion-cub Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The ASIS CTF organizers sure like compressing files… Running the simple executable results in an error: Let’s use ltrace to see what goes wrong (with the -C option to decode/demangle C++ function names): It’s trying to open a file. Let’s use strace to monitor system

```bash
7z x simple_f0455e55c1d236a28387d04d5a8672ad
```

**Expected:** 1f8b0808928d2f540003666c61672e706e67000192016dfe89504e470d0a
1a0a0000000d494844520000006f0000006f0103000000d80b0c23000000
06504c5445000000ffffffa5d99fdd0000000274524e53ffffc8b5dfc700
0000097048597300000b1200000b1201d2dd7efc0000012449444154388d
d5d431ae84201006e079b1a0d30b90cc35e8b8925e40e5027a253aae41e2
05b0a320ce1bb2bbef651b87668b25167e0501867f007a1bf01d4c004be8
76af0150e449650a71087aa1067afee9762aa36ae2a8746f7523674bbb2f
4de4250c12fd6ff2867cde2968fefe8e7f431e17943af155d81b26d06068
b3dd661a68d005987cfc219997e23b8ab3c24bc9a4808e3acab4da065204
a541e166506402e4592ec71148e499cbe0f914b42a99c91eb59221824591
e4613475b9dd93c804e4087a13472bf3ac05e7781f6b0b0326551be77147
02b35e38540a0064f2481c6fc2d3cbe4c472bc5dd613c9e45e98a10c19cf
576bdc915b9213cbbb524d9c88d73ab667ad44d667e419957b72ffdace79
bc8ccc47fff696eb2ff3734feea7f80bb686232e7a493424000000004945
4e44ae426082fb73fb8e92010000

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc lion-cub unxz lion-cub Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The ASIS CTF organizers sure like compressing files… Running the simple executable results in an error: Let’s use ltrace to see what goes wrong (with the -C option to decode/demangle C++ function names): It’s trying to open a file. Let’s use strace to monitor system

```bash
file lion-cub
lion-cub: gzip compressed data, from Unix, last modified: Sat Oct 11 11:44:23 2014
```

**Expected:** 1f8b0808928d2f540003666c61672e706e67000192016dfe89504e470d0a
1a0a0000000d494844520000006f0000006f0103000000d80b0c23000000
06504c5445000000ffffffa5d99fdd0000000274524e53ffffc8b5dfc700
0000097048597300000b1200000b1201d2dd7efc0000012449444154388d
d5d431ae84201006e079b1a0d30b90cc35e8b8925e40e5027a253aae41e2
05b0a320ce1bb2bbef651b87668b25167e0501867f007a1bf01d4c004be8
76af0150e449650a71087aa1067afee9762aa36ae2a8746f7523674bbb2f
4de4250c12fd6ff2867cde2968fefe8e7f431e17943af155d81b26d06068
b3dd661a68d005987cfc219997e23b8ab3c24bc9a4808e3acab4da065204
a541e166506402e4592ec71148e499cbe0f914b42a99c91eb59221824591
e4613475b9dd93c804e4087a13472bf3ac05e7781f6b0b0326551be77147
02b35e38540a0064f2481c6fc2d3cbe4c472bc5dd613c9e45e98a10c19cf
576bdc915b9213cbbb524d9c88d73ab667ad44d667e419957b72ffdace79
bc8ccc47fff696eb2ff3734feea7f80bb686232e7a493424000000004945
4e44ae426082fb73fb8e92010000

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/lion-cub/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/lion-cub/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
