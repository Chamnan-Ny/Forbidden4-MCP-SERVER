# baby pwn 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-088E1B4277496582`
> Repository: UofTCTF/uoftctf-2025-chals-public
> Original path: baby-pwn-2/solve/solve.md
> Source: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/baby-pwn-2/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Uoftctf 2025 Chals Public
**Difficulty:** 

## Description

The vulnerability lies in the use of the gets function, which does not check the length of the input. This allows an attacker to overflow the buffer and use shellcode to overwrite the return address with a shell command. The leaked address shows where the buffer or return address is located in memory. The shellcode can be found at https://shell-storm.org/. We add the xor rax, rax instruction to clear the rax register before calling the execve syscall. This is necessary because the execve syscall expects the rax register to be 0. Also, clear rdx because envp can be NULL. There will be noops (0x90) in the shellcode to ensure that the shellcode is executed correctly. The payload will be the shellcode followed by more noops to fill the buffer, and then the address of the buffer/return address. Then we can send the payload to the program to get the flag. The full script is in solve.py.

## Concept

The vulnerability lies in the use of the gets function, which does not check the length of the input. This allows an attacker to overflow the buffer and use shellcode to overwrite the return address with a shell command. The leaked address shows where the buffer or return address is located in memory. The shellcode can be found at https://shell-storm.org/. We add the xor rax, rax instruction to clear the rax register before calling the execve syscall. This is necessary because the execve syscall expects the rax register to be 0. Also, clear rdx because envp can be NULL. There will be noops (0x90) in the shellcode to ensure that the shellcode is executed correctly. The payload will be the shellcode followed by more noops to fill the buffer, and then the address of the buffer/return address. Then we can send the payload to the program to get the flag. The full script is in solve.py.

## Objective

Reproduce the documented solution for baby pwn 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

pwntools

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```py
from pwn import *
# Overwrite buffer + saved RBP + saved return address
payload = shellcode.ljust(64, asm('nop'))  # Inject shellcode at the start
payload += asm('nop') * 8  # Saved RBP padding
# Overwrite return address to point to the buffer
payload += p64(buffer_address)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
from pwn import *
p = process('./baby-pwn-2')
p.sendline(payload)
p.interactive()
```

## Source

- Repository: `UofTCTF/uoftctf-2025-chals-public`
- Path: `baby-pwn-2/solve/solve.md`
- Commit: `86cbd20dd46d8548862b448eb1730a1ee998cdb3`
- URL: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/baby-pwn-2/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
