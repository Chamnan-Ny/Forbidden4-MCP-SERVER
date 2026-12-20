# dadadb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E038EC0DB50EF47`
> Repository: pwning/public-writeup
> Original path: hitcon2019/dadadb/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2019/dadadb/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Hitcon 2019
**Difficulty:** 

## Description

The binary tries to simulate a simple key-data kind of database utility. We can basically add new key-value pair, read the value for key and free the key. For updating currently existing key, it basically free the value pointer first and updates the value pointer with new buffer.

## Concept

The vulnerability is in the add function where if you try to add new data for the key which already exists, it will free the previous data buffer and allocate new buffer for the new size, however the size which is read for input is not updated in the main structure (which stores the key and pointer to the data buffer) and hence it ends up writing the number of bytes that the first allocated buffer had for that key, leading to heap overflow and out of bounds read.

## Objective

Reproduce the documented solution for dadadb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit

## Tools

python, file

## Phases

### exploitation: Exploit

After logging in, we allocate our first key-data pair such that chunk allocated for value is also the same size or similar to the size of chunk we use for key structure. Allocate another key-data pair of huge size (atleast 0x70 * 3 + 0x40, we choose 0x300). Free the first allocation and allocate/update value buffer for second key with something of size whose chunk will be allocated at the place where first key was allocated (now since the size is small, we would have an overflow here). Allocate

Documented artifact:
---+-----------+-----------+-----------+-----
   |data 2     |key3 struc |key2 struc |
---+-----------+-----------+-----------+-----
    ^________________________|

**Expected:** ➜  /tmp python x.py
[+] Opening connection to {target_ip} on port 4869: Done
[*] heapbase: 0x261d4850000
[*] encoding: 0xaf8640b34338
[*] ntdll: 0x7ff94e161000
[*] image: 0x7ff7de140000
[*] kernel32: 0x7ff94e011000
[*] fopen: 0x7ff94b2f1770
[*] puts: 0x7ff94b300760
[*] fread: 0x7ff94b2981c0
[*] peb: 0xaf3372d000
[*] teb: 0xaf3372e000
[*] stack base: 0xaf335fd000
[*] useful info: 0xaf335ff910
[*] cookie: 0x90f720f5a869
[!] Could not find system include headers for amd64-windows
[*] Switching to interactive mode
Done!
<REDACTED_FLAG>
Try to learn breath of shadow to kill demon !
[*] Got EOF while reading in interactive
$
[*] Closed connection to {target_ip} port 4869
[*] Got EOF while sending in interactive
➜  /tmp

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2019/dadadb/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2019/dadadb/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
