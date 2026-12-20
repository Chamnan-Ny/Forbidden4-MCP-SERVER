# Securinets Quals CTF 2015: reverse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1CEA051908795214`
> Repository: ctfs/write-ups-2015
> Original path: securinets-ctf-2015/crack/reverse/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/securinets-ctf-2015/crack/reverse/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Securinets CTF 2015
**Difficulty:** 

## Description

by Freddrickk That's my first write-up ever, so I apologize in advance if this is a bit clumsy. What we have here is an ASPack packed binary. Usually, the proper way to solve a packed binary is to put a breakpoint at the end of the unpacking process and get a memory dump at that point. Then, we would only have to fix the import table using tools like importREC and we'd be ready to begin reversing. However, I wasn't able to achieve that quickly with this binary. I had problem stoping at popad, which is a good sign that the binary is done unpacking. What I did is I used ollydbg and when the GUI started, I pressed pause, start, pause, I clicked on the GUI app to bring focus to it and somehow, o

## Concept

by Freddrickk That's my first write-up ever, so I apologize in advance if this is a bit clumsy. What we have here is an ASPack packed binary. Usually, the proper way to solve a packed binary is to put a breakpoint at the end of the unpacking process and get a memory dump at that point. Then, we would only have to fix the import table using tools like importREC and we'd be ready to begin reversing. However, I wasn't able to achieve that quickly with this binary. I had problem stoping at popad, which is a good sign that the binary is done unpacking. What I did is I used ollydbg and when the GUI started, I pressed pause, start, pause, I clicked on the GUI app to bring focus to it and somehow, o

## Objective

Reproduce the documented solution for Securinets Quals CTF 2015: reverse and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python

## Phases

### analysis: Write-up

by Freddrickk That's my first write-up ever, so I apologize in advance if this is a bit clumsy. What we have here is an ASPack packed binary. Usually, the proper way to solve a packed binary is to put a breakpoint at the end of the unpacking process and get a memory dump at that point. Then, we would only have to fix the import table using tools like importREC and we'd be ready to begin reversing. However, I wasn't able to achieve that quickly with this binary. I had problem stoping at popad, wh

Documented artifact:
Here, we know that our letter + 0x42 = 0x9b, so 0x9b - 0x42 is our char : 'Y'
This char is the last char of the key as it must be at the 16th position
(`EBP-231`)

Math are pretty much that simple for the remainder of the code. The most
"tricky" part is when one value is computed based on another key value like this :

**Expected:** From here it's pretty straight forward. The binary uses a very basic validation
subroutine to make sure that you entered a valid e-mail address. If so, it runs
that code to validate the key you entered.
...
So let's take a quick look at it.

First of all, we find out that the key will be 0x10 bytes long, so 16 bytes.
...
Accessing our key input was done using `EBP-240` so we know that the key
will be from `EBP-240` to `EBP-231`. From here, it's only arithmetic. It's
pretty straight forward.
...
Ok, so the first char is 0x42 : 'B'

### analysis: Write-up (command 2)

by Freddrickk That's my first write-up ever, so I apologize in advance if this is a bit clumsy. What we have here is an ASPack packed binary. Usually, the proper way to solve a packed binary is to put a breakpoint at the end of the unpacking process and get a memory dump at that point. Then, we would only have to fix the import table using tools like importREC and we'd be ready to begin reversing. However, I wasn't able to achieve that quickly with this binary. I had problem stoping at popad, wh

Documented artifact:
So, on line `012411ED`, the 3rd char (`EBP-23E`) is moved into ECX register.
What we're looking at right now, is at address `01241200` and the followings.
The 14th char (`EBP-233`) must be: our char + ECX = 0x9b.
So we have to take our 3rd char computed just before and substract it from 0x9b
and we get our char. That's pretty much the trickiest arithmetic we have to do.

I did all the math by hand and wrote that python script to print the key from the hex values :

**Expected:** From here it's pretty straight forward. The binary uses a very basic validation
subroutine to make sure that you entered a valid e-mail address. If so, it runs
that code to validate the key you entered.
...
So let's take a quick look at it.

First of all, we find out that the key will be 0x10 bytes long, so 16 bytes.
...
Accessing our key input was done using `EBP-240` so we know that the key
will be from `EBP-240` to `EBP-231`. From here, it's only arithmetic. It's
pretty straight forward.
...
Ok, so the first char is 0x42 : 'B'

### analysis: Write-up (command 3)

by Freddrickk That's my first write-up ever, so I apologize in advance if this is a bit clumsy. What we have here is an ASPack packed binary. Usually, the proper way to solve a packed binary is to put a breakpoint at the end of the unpacking process and get a memory dump at that point. Then, we would only have to fix the import table using tools like importREC and we'd be ready to begin reversing. However, I wasn't able to achieve that quickly with this binary. I had problem stoping at popad, wh

Documented artifact:
The key is : BZ9dmq4c8g9G7bAY

## Other write-ups and resources

*

**Expected:** From here it's pretty straight forward. The binary uses a very basic validation
subroutine to make sure that you entered a valid e-mail address. If so, it runs
that code to validate the key you entered.
...
So let's take a quick look at it.

First of all, we find out that the key will be 0x10 bytes long, so 16 bytes.
...
Accessing our key input was done using `EBP-240` so we know that the key
will be from `EBP-240` to `EBP-231`. From here, it's only arithmetic. It's
pretty straight forward.
...
Ok, so the first char is 0x42 : 'B'

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `securinets-ctf-2015/crack/reverse/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/securinets-ctf-2015/crack/reverse/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
