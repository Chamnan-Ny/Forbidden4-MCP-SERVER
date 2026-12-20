# Tenet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A9596AD71037671`
> Repository: FrenchRoomba/ctf-writeup-HITCON-CTF-2020
> Original path: tenet/README.md
> Source: https://github.com/FrenchRoomba/ctf-writeup-HITCON-CTF-2020/blob/0cfe3b00bd27a0fdef49e9bd233914674475bf3c/tenet/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You have to start looking at the world in a new way. nc {target_ip} 9427 tenet-1050118538f6f01c2ad0049587dc0828e8a4f132e539e110f0cb04a8c17b78bf.tar.gz

## Concept

You have to start looking at the world in a new way. nc {target_ip} 9427 tenet-1050118538f6f01c2ad0049587dc0828e8a4f132e539e110f0cb04a8c17b78bf.tar.gz

## Objective

Reproduce the documented solution for Tenet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Our shellcode: Hacking Edition

## Tools

netcat, file

## Phases

### exploitation: Our shellcode: Hacking Edition

Using all our hard-earned reversing knowledge, we can put together the following instructions that will smuggle our value appropriately: The script we used to automate creation of this exploit, as well as for testing, is the aptly named hack.py.

```asm
# Move the secret value into the xmm1 register
movq xmm1, [0x2170000]
# Permute the ymm1 register such that the lower value (xmm1) is moved into the high bits too
VPERM2F128 ymm1, ymm1, ymm1, 0

# Erase the secret from memory when forwards, store the secret into memory when backwards
xor rax, rax
mov [0x2170000], rax

# Move the value from the xmm1 register into rax
movq rax, xmm1
# Permute the ymm1 register such that the higher value is stored into the lower bits
# When forward, this is the secret, and when backwards, this is still the secret, as it's never cleared
VPERM2F128 ymm1, ymm1, ymm1, 1

# Call exit() syscall
mov rax, 60
syscall
```

## Source

- Repository: `FrenchRoomba/ctf-writeup-HITCON-CTF-2020`
- Path: `tenet/README.md`
- Commit: `0cfe3b00bd27a0fdef49e9bd233914674475bf3c`
- URL: https://github.com/FrenchRoomba/ctf-writeup-HITCON-CTF-2020/blob/0cfe3b00bd27a0fdef49e9bd233914674475bf3c/tenet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
