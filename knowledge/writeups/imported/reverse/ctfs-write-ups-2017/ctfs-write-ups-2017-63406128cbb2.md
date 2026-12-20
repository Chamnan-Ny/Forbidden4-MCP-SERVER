# Ph0wn CTF: Weather station stage 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B474401035D9B688`
> Repository: ctfs/write-ups-2017
> Original path: ph0wn-ctf-2017/reverse/weather-station-stage2-150/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/reverse/weather-station-stage2-150/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Ph 0 Wn CTF 2017
**Difficulty:** 

## Description

You're connected, okay. But, the OEM setup menu is restricted by a password. Fortunately, the running firmware is provided. It's time to look inside and see if the password could be recovered. Advice 1 : The firmware is provided in .elf and .bin format. It's the same version, it's up to you to use your preferred format, but a strong advice is to use the .elf file. Advice 2: the function at @ 0x800CA88 is only here to hide the flag. Solve this task will never ask you to reverse this complex obfuscation function. If you do, you'll lose time and all the interest of the challenge. To score this challenge please enter a flag in the form of <REDACTED_FLAG>. Author: Phil

## Concept

You're connected, okay. But, the OEM setup menu is restricted by a password. Fortunately, the running firmware is provided. It's time to look inside and see if the password could be recovered. Advice 1 : The firmware is provided in .elf and .bin format. It's the same version, it's up to you to use your preferred format, but a strong advice is to use the .elf file. Advice 2: the function at @ 0x800CA88 is only here to hide the flag. Solve this task will never ask you to reverse this complex obfuscation function. If you do, you'll lose time and all the interest of the challenge. To score this challenge please enter a flag in the form of <REDACTED_FLAG>. Author: Phil

## Objective

Reproduce the documented solution for Ph0wn CTF: Weather station stage 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, file, radare2

## Phases

### analysis: Write-up

The firmware (WeatherBase.elf) is an ELF binary compiled for ARM architecture. With a cross-reference on the string "Password:" (string asked by the binary to enter the administration menu), we find the function that checks the input password. This function is located at *0x0800d5d8*. Via a static analyse, we understand that each password character 'p' must verifies the expression (a XOR p) - k = 0*, with: a*: a character from the string "W362T7uC" k*: equal to 3 or 7 depending on the byte parit

```python
#!/usr/bin/python3

a="W362T7uC"
b="SuperSec"
p = ""

for i in range(0,8):
    if ((ord(b[i])) & 1):
        k = 7
    else:
        k = 3

    p += chr((ord(a[i]) ) ^ k)

print("The password is: {}".format(p))
```

**Expected:** [0x0800f520]> iz~Password:
<REDACTED_SECRET> paddr=0x00025a64 ordinal=104 sz=11 len=10 section=.rodata type=ascii string=Password: 
<REDACTED_SECRET> axt 0x08015a64
(nofunc) 0x800d6ec [null] ldrh r4, [r4, r1] 
[0x08015a64]> axt 0x800d6ec
fcn.0800d5d8 0x800d5dc [data] ldr r2, [0x0800d6ec]

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `ph0wn-ctf-2017/reverse/weather-station-stage2-150/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/reverse/weather-station-stage2-150/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
