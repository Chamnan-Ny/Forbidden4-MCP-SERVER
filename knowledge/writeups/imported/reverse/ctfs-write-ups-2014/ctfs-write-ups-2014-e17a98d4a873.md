# ASIS Cyber Security Contest Finals 2014: ASIS calc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D00A473E4EFC7EF8`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/asis-calc/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/asis-calc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc calc unxz calc Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: We were able to get this executable running on a Debian 8 installation. Let’s explore it: So it’s a real calculator that properly parses input. These things are usually made with Flex/Bison. Is this calculator also made with these tools? It indeed uses Flex. Let’s load it in IDA and locate where each token is handled. Remember that Flex converts an input stream (raw ASCII characters) to a token stream (think of them as classes like NUMBER, SUM, VARIABLE, etc). In the sc

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc calc unxz calc Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: We were able to get this executable running on a Debian 8 installation. Let’s explore it: So it’s a real calculator that properly parses input. These things are usually made with Flex/Bison. Is this calculator also made with these tools? It indeed uses Flex. Let’s load it in IDA and locate where each token is handled. Remember that Flex converts an input stream (raw ASCII characters) to a token stream (think of them as classes like NUMBER, SUM, VARIABLE, etc). In the sc

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: ASIS calc and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, gdb, strings, file

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc calc unxz calc Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: We were able to get this executable running on a Debian 8 installation. Let’s explore it: So it’s a real calculator that properly parses input. These things are usually made with Flex/Bison. Is this calculator also made with these tools? It indeed uses Flex. Let’s load it i

```bash
file ASIScalc_c4b96a8c1eb9d0881f0c599456d0fceb
ASIScalc_c4b96a8c1eb9d0881f0c599456d0fceb: xz compressed data
```

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc calc unxz calc Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: We were able to get this executable running on a Debian 8 installation. Let’s explore it: So it’s a real calculator that properly parses input. These things are usually made with Flex/Bison. Is this calculator also made with these tools? It indeed uses Flex. Let’s load it i

```bash
7z x ASIScalc_c4b96a8c1eb9d0881f0c599456d0fceb
```

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc calc unxz calc Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: We were able to get this executable running on a Debian 8 installation. Let’s explore it: So it’s a real calculator that properly parses input. These things are usually made with Flex/Bison. Is this calculator also made with these tools? It indeed uses Flex. Let’s load it i

```bash
file calc
calc: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.32, stripped
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/asis-calc/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/asis-calc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
