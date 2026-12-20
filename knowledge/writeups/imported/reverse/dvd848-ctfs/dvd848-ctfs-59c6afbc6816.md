# Let's get dynamic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-33126A7FE9010784`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Lets_get_dynamic.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Lets_get_dynamic.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you tell what this file is reading? An assembly file was attached.

## Concept

Can you tell what this file is reading? An assembly file was attached.

## Objective

Reproduce the documented solution for Let's get dynamic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

gdb, file, ltrace

## Phases

### exploitation: Solution

First, we'll compile the assembly file: Then we'll run it: Well, that doesn't seem right. Perhaps running it with ltrace will reveal something new? We can see a memcmp, let's set a breakpoint there: The flag: <REDACTED_FLAG>

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Lets_get_dynamic]
└─$ ./chall
test
Correct! You entered the flag.
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Lets_get_dynamic]
└─$ gcc chall.S -o chall

### exploitation: Solution (command 2)

First, we'll compile the assembly file: Then we'll run it: Well, that doesn't seem right. Perhaps running it with ltrace will reveal something new? We can see a memcmp, let's set a breakpoint there: The flag: <REDACTED_FLAG>

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Lets_get_dynamic]
└─$ ltrace ./chall
fgets(test
"test\n", 49, 0x7faf0ae14980)                                                                                             = 0x7ffd4e0ebac0
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)                         = 49
strlen("\024\266gp\232\020l9\360\220YI\261\032\3522\376\3100\322\227\250\232\320\v}\017\260\204{","...)
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Lets_get_dynamic]
└─$ gcc chall.S -o chall

### exploitation: Solution (command 3)

First, we'll compile the assembly file: Then we'll run it: Well, that doesn't seem right. Perhaps running it with ltrace will reveal something new? We can see a memcmp, let's set a breakpoint there: The flag: <REDACTED_FLAG>

```bash
gef>  b *0x00005555555552f6
Breakpoint 2 at 0x5555555552f6
gef>  c
gef>  printf "%s\n", $rdi
test
gef>  printf "%s\n", $rsi
<REDACTED_FLAG>
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Lets_get_dynamic]
└─$ gcc chall.S -o chall

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Lets_get_dynamic.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Lets_get_dynamic.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
