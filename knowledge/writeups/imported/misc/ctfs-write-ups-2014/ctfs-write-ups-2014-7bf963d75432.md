# Hack.lu CTF 2014: The Union

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F15611165B65F75B`
> Repository: ctfs/write-ups-2014
> Original path: hack-lu-ctf-2014/the-union/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/the-union/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hack Lu CTF 2014
**Difficulty:** 

## Description

When connecting to the server, it greets us with the following prompt: By looking at the disassembly of the binary, we figure out that the password is the string gold>silver, concatenated with the contents of the file salt.txt, which we don’t know. When playing with the binary locally, we noticed the following oddity: even if we had a trailing newline in the salt.txt, we could still get access even though the input password is read without the trailing newline. This caused us to take a closer look at the string comparison part of the code: At this point we recalled the hint “not everything is what it seems to be” and figured that probably not strcmp is called, but memcmp, which takes an addi

## Concept

When connecting to the server, it greets us with the following prompt: By looking at the disassembly of the binary, we figure out that the password is the string gold>silver, concatenated with the contents of the file salt.txt, which we don’t know. When playing with the binary locally, we noticed the following oddity: even if we had a trailing newline in the salt.txt, we could still get access even though the input password is read without the trailing newline. This caused us to take a closer look at the string comparison part of the code: At this point we recalled the hint “not everything is what it seems to be” and figured that probably not strcmp is called, but memcmp, which takes an addi

## Objective

Reproduce the documented solution for Hack.lu CTF 2014: The Union and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, strings, file

## Phases

### analysis: Write-up

When connecting to the server, it greets us with the following prompt: By looking at the disassembly of the binary, we figure out that the password is the string gold>silver, concatenated with the contents of the file salt.txt, which we don’t know. When playing with the binary locally, we noticed the following oddity: even if we had a trailing newline in the salt.txt, we could still get access even though the input password is read without the trailing newline. This caused us to take a closer lo

Documented artifact:
Welcome to
 _   _                        _             _
| |_| |__   ___   _   _ _ __ (_) ___  _ __ ( )___
| __| '_ \ / _ \ | | | | '_ \| |/ _ \| '_ \|// __|
| |_| | | |  __/ | |_| | | | | | (_) | | | | \__ \
 \__|_| |_|\___|  \__,_|_| |_|_|\___/|_| |_| |___/

			mining archive.

Please give the unions slogan and secret word:

### analysis: Write-up (command 2)

When connecting to the server, it greets us with the following prompt: By looking at the disassembly of the binary, we figure out that the password is the string gold>silver, concatenated with the contents of the file salt.txt, which we don’t know. When playing with the binary locally, we noticed the following oddity: even if we had a trailing newline in the salt.txt, we could still get access even though the input password is read without the trailing newline. This caused us to take a closer lo

Documented artifact:
080489af         mov        dword [ss:esp+0x8], 0xc         # argument 3 ??
080489b7         mov        eax, dword [ss:ebp+var_40]
080489ba         mov        dword [ss:esp+0x4], eax         # argument 2
080489be         lea        eax, dword [ss:ebp+var_21]
080489c1         mov        dword [ss:esp], eax             # argument 1
080489c4         call       strcmp@PLT
080489c9         test       eax, eax
080489cb         jne        0x80488fc

### analysis: Write-up (command 3)

When connecting to the server, it greets us with the following prompt: By looking at the disassembly of the binary, we figure out that the password is the string gold>silver, concatenated with the contents of the file salt.txt, which we don’t know. When playing with the binary locally, we noticed the following oddity: even if we had a trailing newline in the salt.txt, we could still get access even though the input password is read without the trailing newline. This caused us to take a closer lo

Documented artifact:
Please give the unions slogan and secret word:
gold>silverb
Correct slogan.

1) Add mine
2) Show mines
3) Delete mine
4) Show profit
5) Exit

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hack-lu-ctf-2014/the-union/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/the-union/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
