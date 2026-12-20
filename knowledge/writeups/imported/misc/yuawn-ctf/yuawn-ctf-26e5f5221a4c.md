# Secure Boot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02F0CC215A03702D`
> Repository: yuawn/CTF
> Original path: 2019/google-ctf/secure-boot/README.md
> Source: https://github.com/yuawn/CTF/blob/21b4244cdae98033b943bbee8c69674510fa7a99/2019/google-ctf/secure-boot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for Secure Boot.

## Concept

Reproduce the documented solution for Secure Boot and recover the flag.

## Objective

Reproduce the documented solution for Secure Boot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
#!/usr/bin/python3
import os
import tempfile

fname = tempfile.NamedTemporaryFile().name

os.system("cp OVMF.fd %s" % (fname))
os.system("chmod u+w %s" % (fname))
os.system("qemu-system-x86_64 -s -monitor /dev/null -m 128M -drive if=pflash,format=raw,file=%s -drive file=fat:rw:contents,format=raw -net none -nographic 2> /dev/null" % (fname))
os.system("rm -rf %s" % (fname))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
UEFI Interactive Shell v2.2
EDK II
UEFI v2.70 (EDK II, 0x00010000)

...

Booting...
Script Error Status: Security Violation (line number 5)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
BdsDxe: loading Boot0000 "UiApp" from Fv(7CB8BDC9-F8EB-4F34-AAEA-3EE4AF6516A1)/FvFile(462CAA21-7614-4503-836E-8AB6F4662331)
BdsDxe: starting Boot0000 "UiApp" from Fv(7CB8BDC9-F8EB-4F34-AAEA-3EE4AF6516A1)/FvFile(462CAA21-7614-4503-836E-8AB6F4662331)
****************************
*                          *
*   Welcome to the BIOS!   *
*                          *
****************************

Password?

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** We'll get several dll files:

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
First check out the `UiApp.dll` for reversing BIOS. There is a simple overflow, password buffer has the length 0x80 byte, but we are able to input 0x8b byte to it, it can just right overwrite the data pointer for 4 byte.

### PoC
* Password: `a` * 0x8a

For now, we can write everywhere and also get the image base of UiApp.dll from crash messege. We decided to overwrite some function pointer to continue booting, but the content to write was uncontrollable, it like the hash value of the password.
Finally we decided to find the password which last byte of hash is nearby enough offset, return address is at `0x7ec18b8`, we overwrite the pointer with `0x7ec18b8 - 0x20 + 1` to overflow the return address for just one byte.
For this password payload:

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** the last byte of hash value of this password is `\x13`, and the original return address is `0x67d4d34`. We overflow it to let it become `0x67d4d13`:

## Source

- Repository: `yuawn/CTF`
- Path: `2019/google-ctf/secure-boot/README.md`
- Commit: `21b4244cdae98033b943bbee8c69674510fa7a99`
- URL: https://github.com/yuawn/CTF/blob/21b4244cdae98033b943bbee8c69674510fa7a99/2019/google-ctf/secure-boot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
