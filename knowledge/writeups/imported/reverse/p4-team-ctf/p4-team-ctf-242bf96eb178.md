# reversing quixotic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEC4E27E5593710D`
> Repository: p4-team/ctf
> Original path: 2016-04-15-plaid-ctf/reversing_quixotic/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-04-15-plaid-ctf/reversing_quixotic/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2016 04 15 Plaid CTF
**Difficulty:** 

## Description

Well yes, it certainly is quite quixotic. (Yes, the flag format is PCTF{} ) In this task, we had a modified curl binary. We were able to notice the main difference with the original binary even without binary diffing - it was enough to run qqq --help to notice the unusual option - --pctfkey KEY. Trying to run it with dummy key gives us wrong message, so we tried to check in debugger how the key is checked. We quickly noticed the following piece of code is executed if we give that argument: In fact, we can see some returns into the middle of strlen function with our key as input, indicating we are on good track. Looking up the magic_buff symbol, we notice it has about a quarter of megabyte in

## Concept

Well yes, it certainly is quite quixotic. (Yes, the flag format is PCTF{} ) In this task, we had a modified curl binary. We were able to notice the main difference with the original binary even without binary diffing - it was enough to run qqq --help to notice the unusual option - --pctfkey KEY. Trying to run it with dummy key gives us wrong message, so we tried to check in debugger how the key is checked. We quickly noticed the following piece of code is executed if we give that argument: In fact, we can see some returns into the middle of strlen function with our key as input, indicating we are on good track. Looking up the magic_buff symbol, we notice it has about a quarter of megabyte in

## Objective

Reproduce the documented solution for reversing quixotic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- quite quixotic quest (Reversing, 300 points, 40 solves)
- quite quixotic quest (Reversing, 300 points, 40 solves) (command 2)

## Tools

curl, python, gdb, file

## Phases

### exploitation: quite quixotic quest (Reversing, 300 points, 40 solves)

Well yes, it certainly is quite quixotic. (Yes, the flag format is PCTF{} ) In this task, we had a modified curl binary. We were able to notice the main difference with the original binary even without binary diffing - it was enough to run qqq --help to notice the unusual option - --pctfkey KEY. Trying to run it with dummy key gives us wrong message, so we tried to check in debugger how the key is checked. We quickly noticed the following piece of code is executed if we give that argument: In fa

Documented artifact:
0x08052aac mov dword [esp], str.Validating_key..._n
0x08052ab3 call sym.curl_mprintf
0x08052ab8 mov edx, dword [ebx + 0x128]
0x08052abe mov eax, obj.magic_buf ; obj.magic_buf
0x08052ac3 mov esp, eax
0x08052ac5 mov eax, edx
0x08052ac7 ret

**Expected:** 0x080ad0df mov esi, edx
0x080ad0e1 ret

### exploitation: quite quixotic quest (Reversing, 300 points, 40 solves) (command 2)

Well yes, it certainly is quite quixotic. (Yes, the flag format is PCTF{} ) In this task, we had a modified curl binary. We were able to notice the main difference with the original binary even without binary diffing - it was enough to run qqq --help to notice the unusual option - --pctfkey KEY. Trying to run it with dummy key gives us wrong message, so we tried to check in debugger how the key is checked. We quickly noticed the following piece of code is executed if we give that argument: In fa

```bash
python brute_md5.py
10620
13567 c0050bdd747721646f14ff008c6978b9
And the flag is...
<REDACTED_FLAG>w!d
```

**Expected:** 0x080ad0df mov esi, edx
0x080ad0e1 ret

## Source

- Repository: `p4-team/ctf`
- Path: `2016-04-15-plaid-ctf/reversing_quixotic/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-04-15-plaid-ctf/reversing_quixotic/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
