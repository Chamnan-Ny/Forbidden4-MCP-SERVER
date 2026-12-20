# Ready Gladiator 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2DA36FE049BB470`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Reverse_Engineering/Ready_Gladiator_2.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Ready_Gladiator_2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/370

## Concept

Challenge link: https://learn.cylabacademy.org/library/370

## Objective

Reproduce the documented solution for Ready Gladiator 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Try #1 - S/D Clear
- Try #2 - stargate
- Try #3 - Gnat

## Tools

netcat

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/370

**Expected:** Level: Medium
Points: 400
Tags: picoCTF 2023, Reverse Engineering, CoreWars
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES
 
Description:
Can you make a CoreWars warrior that wins every single round?
Your opponent is the Imp. The source is available here. 

If you wanted to pit the Imp against himself, you could download the Imp and connect to the CoreWars server like this:
nc saturn.picoctf.net 54966 < imp.red

To get the flag, you must beat the Imp all 100 rounds.

Hints:
 1. If your warrior is close, try again, it may work on subsequent tries... why is that?

### analysis: Try #1 - S/D Clear

I first tried the S/D Clear warrior But there were only ties with 'The Imp'

**Expected:** ;redcode-94
;name S/D Clear
;author David Moore
;assert 1

org start

gate  spl   #-1,  100
s     dat    -1,    7
start mov    *s, >gate
      djn.a  -1,  gate
      djn.a  -2, }s

end

### analysis: Try #2 - stargate

Next, I tried stargate Stargate worked much better and won 90-99 times against 'The Imp'. But unfortunately, I never got it to win 100 times.

**Expected:** ;name stargate
;assert 1

org stun

gate    dat     stun,kill+10
for 10
        dat     0,0
rof

stun    spl     #kill-gate,kill-gate+10
        mov     *gate,>gate
        djn.f   -1,{gate-kill-15
kill    dat     kill-gate,kill-gate+10
end

### analysis: Try #3 - Gnat

Finally, I found Gnat It was slightly modified - the end and assert lines were added. And the Gnat won 100 times For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/Reverse_Engineering/Ready_Gladiator_2]
└─$ nc saturn.picoctf.net 54966 }
```

**Expected:** ;redcode verbose
;author J.Cisek
;name Gnat
;date 4/16/92
;assert 1

gnat    mov -1, <-2
        jmp gnat, <-3
end

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Reverse_Engineering/Ready_Gladiator_2.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Ready_Gladiator_2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
