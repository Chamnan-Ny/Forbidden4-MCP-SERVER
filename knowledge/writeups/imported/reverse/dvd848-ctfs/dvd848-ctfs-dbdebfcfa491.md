# Radix's Terminal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C58C85B51D9B2BFB`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/Radix's Terminal.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/Radix's%20Terminal.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you find the password to Radix's login? A binary file was attached.

## Concept

Can you find the password to Radix's login? A binary file was attached.

## Objective

Reproduce the documented solution for Radix's Terminal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

strings, file, ltrace

## Phases

### exploitation: Solution:

Let's run the program and inspect the output: We need to provide a password. ltrace can give us some insights about the logic executed by the program: So it compares cGFzc3dvcmQ= with cGljb0NURntiQXNFXzY0X2VOQ29EaU5n.... cGFzc3dvcmQ= is simply our argument, decoded as base64: We need to find the string that our input is being compared to. Running strings on the binary provides too many result, but if we just search for string of length 30+, we get: The first result is what we're looking for. Let

```bash
root@kali:/media/sf_CTFs/pico/Radixs_Terminal# ./radix
Please provide a password!
root@kali:/media/sf_CTFs/pico/Radixs_Terminal# ./radix password
Incorrect Password!
```

**Expected:** output: We need to provide a password.

### exploitation: Solution: (command 2)

Let's run the program and inspect the output: We need to provide a password. ltrace can give us some insights about the logic executed by the program: So it compares cGFzc3dvcmQ= with cGljb0NURntiQXNFXzY0X2VOQ29EaU5n.... cGFzc3dvcmQ= is simply our argument, decoded as base64: We need to find the string that our input is being compared to. Running strings on the binary provides too many result, but if we just search for string of length 30+, we get: The first result is what we're looking for. Let

Documented artifact:
root@kali:/media/sf_CTFs/pico/Radixs_Terminal# ltrace ./radix password
__libc_start_main(0x8048737, 2, 0xffcd60b4, 0x80487d0 
setvbuf(0xf7f7bd80, 0, 2, 0)                                                                                      = 0
strlen("password")                                                                                                = 8
strncmp("cGFzc3dvcmQ=\302", "cGljb0NURntiQXNFXzY0X2VOQ29EaU5n"..., 12)                                            = -1
puts("Incorrect Password!"Incorrect Password!
)                                                                                       = 20
+++ exited (status 255) +++

**Expected:** output: We need to provide a password.

### exploitation: Solution: (command 3)

Let's run the program and inspect the output: We need to provide a password. ltrace can give us some insights about the logic executed by the program: So it compares cGFzc3dvcmQ= with cGljb0NURntiQXNFXzY0X2VOQ29EaU5n.... cGFzc3dvcmQ= is simply our argument, decoded as base64: We need to find the string that our input is being compared to. Running strings on the binary provides too many result, but if we just search for string of length 30+, we get: The first result is what we're looking for. Let

```bash
# echo "cGFzc3dvcmQ=" | base64 -d && echo
password
```

**Expected:** output: We need to provide a password.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/Radix's Terminal.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/Radix's%20Terminal.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
