# Hurry up! Wait!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8C71B107BD3B172`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Hurry_up_Wait.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Hurry_up_Wait.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

Let's open the file with Ghidra. We can see many function names prefixed with "ada". Most are very short, and one stands out: The first function seems to add a runtime delay for a very long time. Let's check what the next function does: There are two different globals referenced here: DAT_00102cd8 and DAT_00102cb8. Each one is referenced twice. What are they? So DAT_00102cd8 is p. What about the next function, FUN_001024aa? Again, we see the same DAT_00102cb8 global from the previous function, together with a new global: DAT_00102cd1: So DAT_00102cd1 is i. This should be enough for us to assume that the first (and last) parameter to adatext_ioput4 is a letter from the flag. We can continue f

## Concept

Let's open the file with Ghidra. We can see many function names prefixed with "ada". Most are very short, and one stands out: The first function seems to add a runtime delay for a very long time. Let's check what the next function does: There are two different globals referenced here: DAT_00102cd8 and DAT_00102cb8. Each one is referenced twice. What are they? So DAT_00102cd8 is p. What about the next function, FUN_001024aa? Again, we see the same DAT_00102cb8 global from the previous function, together with a new global: DAT_00102cd1: So DAT_00102cd1 is i. This should be enough for us to assume that the first (and last) parameter to adatext_ioput4 is a letter from the flag. We can continue f

## Objective

Reproduce the documented solution for Hurry up! Wait! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, ghidra

## Phases

### exploitation: Solution

Let's open the file with Ghidra. We can see many function names prefixed with "ada". Most are very short, and one stands out: The first function seems to add a runtime delay for a very long time. Let's check what the next function does: There are two different globals referenced here: DAT_00102cd8 and DAT_00102cb8. Each one is referenced twice. What are they? So DAT_00102cd8 is p. What about the next function, FUN_001024aa? Again, we see the same DAT_00102cb8 global from the previous function, t

```c
void FUN_0010298a(void)

{
  ada__calendar__delays__delay_for(1000000000000000);
  FUN_00102616();
  FUN_001024aa();
  FUN_00102372();
  FUN_001025e2();
  FUN_00102852();
  FUN_00102886();
  FUN_001028ba();
  FUN_00102922();
  FUN_001023a6();
  FUN_00102136();
  FUN_00102206();
  FUN_0010230a();
  FUN_00102206();
  FUN_0010257a();
  FUN_001028ee();
  FUN_0010240e();
  FUN_001026e6();
  FUN_00102782();
  FUN_001028ee();
  FUN_001023da();
  FUN_0010230a();
  FUN_0010233e();
  FUN_0010226e();
  FUN_001022a2();
  FUN_001023da();
  FUN_001021d2();
  FUN_00102956();
  return;
}
```

**Expected:** we see the same DAT_00102cb8 global from the previous function, together with a new global: DAT_00102cd1: So DAT_00102cd1 is i.

### exploitation: Solution (command 2)

Let's open the file with Ghidra. We can see many function names prefixed with "ada". Most are very short, and one stands out: The first function seems to add a runtime delay for a very long time. Let's check what the next function does: There are two different globals referenced here: DAT_00102cd8 and DAT_00102cb8. Each one is referenced twice. What are they? So DAT_00102cd8 is p. What about the next function, FUN_001024aa? Again, we see the same DAT_00102cb8 global from the previous function, t

```c
void FUN_00102616(void)

{
  ada__text_io__put__4(&DAT_00102cd8,&DAT_00102cb8,&DAT_00102cb8,&DAT_00102cd8);
  return;
}
```

**Expected:** we see the same DAT_00102cb8 global from the previous function, together with a new global: DAT_00102cd1: So DAT_00102cd1 is i.

### exploitation: Solution (command 3)

Let's open the file with Ghidra. We can see many function names prefixed with "ada". Most are very short, and one stands out: The first function seems to add a runtime delay for a very long time. Let's check what the next function does: There are two different globals referenced here: DAT_00102cd8 and DAT_00102cb8. Each one is referenced twice. What are they? So DAT_00102cd8 is p. What about the next function, FUN_001024aa? Again, we see the same DAT_00102cb8 global from the previous function, t

Documented artifact:
DAT_00102cd8                                    XREF[3]:     FUN_00102616:0010261f(*), 
                                                                                          FUN_00102616:0010262d(*), 
                                                                                          FUN_00102616:00102636(*)  
        00102cd8 70              ??         70h    p

; ...

                             DAT_00102cb8                                    XREF[84]:    FUN_00102102:00102112(*), 
                                                                                          FUN_00102102:00102125(*), 
                                                                                          FUN_00102206:00102216(*), 
                                                                                          FUN_00102206:00102229(*), 
                                                                                          FUN_0010223a:0010224a(*),

**Expected:** we see the same DAT_00102cb8 global from the previous function, together with a new global: DAT_00102cd1: So DAT_00102cd1 is i.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Hurry_up_Wait.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Hurry_up_Wait.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
