# baby pwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FDF18CD8CD77ABDC`
> Repository: UofTCTF/uoftctf-2025-chals-public
> Original path: baby-pwn/solve/solve.md
> Source: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/baby-pwn/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Uoftctf 2025 Chals Public
**Difficulty:** 

## Description

The payload needs to overflow the buffer and overwrite the return address with the address of the secret function. The buffer is 64 bytes, and the saved return address is 8 bytes after the buffer. The program gives us the address of the secret function. The payload will be 72 bytes of padding followed by the address of the secret function. Then we can send the payload to the program to get the flag. The full script is at solve.py.

## Concept

The payload needs to overflow the buffer and overwrite the return address with the address of the secret function. The buffer is 64 bytes, and the saved return address is 8 bytes after the buffer. The program gives us the address of the secret function. The payload will be 72 bytes of padding followed by the address of the secret function. Then we can send the payload to the program to get the flag. The full script is at solve.py.

## Objective

Reproduce the documented solution for baby pwn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```py
payload = b'A' * 72 + p64(secret_function)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
p = process('./baby-pwn')
p.sendline(payload)
p.interactive()
```

## Source

- Repository: `UofTCTF/uoftctf-2025-chals-public`
- Path: `baby-pwn/solve/solve.md`
- Commit: `86cbd20dd46d8548862b448eb1730a1ee998cdb3`
- URL: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/baby-pwn/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
