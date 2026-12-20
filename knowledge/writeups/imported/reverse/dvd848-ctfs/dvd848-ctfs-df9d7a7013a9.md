# Cheesy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C071CD32C9E32F04`
> Repository: Dvd848/CTFs
> Original path: 2019_TAMUctf/Cheesy.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Cheesy.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2019 TAMUctf
**Difficulty:** 

## Description

Where will you find the flag? A binary file was attached.

## Concept

Where will you find the flag? A binary file was attached.

## Objective

Reproduce the documented solution for Cheesy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

strings, file

## Phases

### exploitation: Solution:

Let's run the file: We get a few string that look like base64. Let's decode them: The bash command above isolates lines 1, 4-7 using head and tail, and then pipes each line to base64 in order to decode it. The last line says that we just missed the flag. Perhaps there's another string in the binary which isn't being printed? Let's scan the binary for anything that looks like base64 using a regex expression: We have a few more results this time. Let's decode them (piping through cat -v to avoid m

```bash
./reversing1
QUFBQUFBQUFBQUFBQUFBQQ==
Hello! I bet you are looking for the flag..
I really like basic encoding.. can you tell what kind I used??
RkxBR2ZsYWdGTEFHZmxhZ0ZMQUdmbGFn
Q2FuIHlvdSByZWNvZ25pemUgYmFzZTY0Pz8=
RkxBR2ZsYWdGTEFHZmxhZ0ZMQUdmbGFn
WW91IGp1c3QgbWlzc2VkIHRoZSBmbGFn
```

### exploitation: Solution: (command 2)

Let's run the file: We get a few string that look like base64. Let's decode them: The bash command above isolates lines 1, 4-7 using head and tail, and then pipes each line to base64 in order to decode it. The last line says that we just missed the flag. Perhaps there's another string in the binary which isn't being printed? Let's scan the binary for anything that looks like base64 using a regex expression: We have a few more results this time. Let's decode them (piping through cat -v to avoid m

```bash
root@kali:/media/sf_CTFs/tamu/Cheesy# for i in 1 4 5 6 7; do ./reversing1 | head -n $i | tail -1 | base64 -d; echo ""; done
AAAAAAAAAAAAAAAA
FLAGflagFLAGflagFLAGflag
Can you recognize base64??
FLAGflagFLAGflagFLAGflag
You just missed the flag
```

### exploitation: Solution: (command 3)

Let's run the file: We get a few string that look like base64. Let's decode them: The bash command above isolates lines 1, 4-7 using head and tail, and then pipes each line to base64 in order to decode it. The last line says that we just missed the flag. Perhaps there's another string in the binary which isn't being printed? Let's scan the binary for anything that looks like base64 using a regex expression: We have a few more results this time. Let's decode them (piping through cat -v to avoid m

```bash
root@kali:/media/sf_CTFs/tamu/Cheesy# strings reversing1 | egrep "^([A-Za-z0-9+/]{4})*([A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=|[A-Za-z0-9+/]{4})$"
CyIk
QUFBQUFBQUFBQUFBQUFBQQ==
RkxBR2ZsYWdGTEFHZmxhZ0ZMQUdmbGFn
Q2FuIHlvdSByZWNvZ25pemUgYmFzZTY0Pz8=
Z2lnZW17M2E1eV9SM3YzcjUxTjYhfQ==
WW91IGp1c3QgbWlzc2VkIHRoZSBmbGFn
zPLR
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_TAMUctf/Cheesy.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Cheesy.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
