# BTC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-322F1201F41529CB`
> Repository: Dvd848/CTFs
> Original path: 2021_IntentCTF/BTC.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_IntentCTF/BTC.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021 IntentCTF
**Difficulty:** 

## Description

Being the only security researcher in the family, you know that every computer related problem will be headed right your way. From giving mom a recommendation before she buys her new laptop, all the way to recovering uncle Joe's pictures from last year's vacation, which have been encrypted by some crappy ransomware. But you won't believe what Joe got himself into this time. He accidentally sent a huge amount of Bitcoin to the wrong address! With no one to turn to, you're now Joe's only hope to unlock his coins and get them back. Help him write an unlocking script that will allow him to reclaim his coins!

## Concept

Being the only security researcher in the family, you know that every computer related problem will be headed right your way. From giving mom a recommendation before she buys her new laptop, all the way to recovering uncle Joe's pictures from last year's vacation, which have been encrypted by some crappy ransomware. But you won't believe what Joe got himself into this time. He accidentally sent a huge amount of Bitcoin to the wrong address! With no one to turn to, you're now Joe's only hope to unlock his coins and get them back. Help him write an unlocking script that will allow him to reclaim his coins!

## Objective

Reproduce the documented solution for BTC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Phases

### exploitation: Solution

We visit the attached website and find details of a transaction transferring 161500.99966998 BTC between two entities. The most significant detail on the page is the following sequence which is marked as a "Pkscript": Bitcoin uses a scripting system for transactions. Forth-like, Script is simple, stack-based, and processed from left to right. It is intentionally not Turing-complete, with no loops. A script is essentially a list of instructions recorded with each transaction that describe how the

Documented artifact:
// Check if unlock stack size is 0x24
OP_DEPTH 
24 
OP_EQUALVERIFY 

// Verify that ( (stack_head - 1) <= 0xff)
01 
OP_PICK 
ff 
OP_LESSTHANOREQUAL 
01 
OP_EQUALVERIFY 

// Verify that ( (stack_head - 2) <= 0xff)
02 
OP_PICK 
ff 
OP_LESSTHANOREQUAL 
01 
OP_EQUALVERIFY 

// Verify that ( (stack_head - i) <= 0xff) for i in 0x3..0x24
03 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
04 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
05 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
06 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
07 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
08 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
09 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
0a OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
0b OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
0c OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
0d OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
0e OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 
0f OP_PICK ff OP_LES

**Expected:** 7401248801017901ffa101018801027901ffa101018801037901ffa101018801047901ffa101018801057901ffa101018801067901ffa101018801077901ffa101018801087901ffa101018801097901ffa1010188010a7901ffa1010188010b7901ffa1010188010c7901ffa1010188010d7901ffa1010188010e7901ffa1010188010f7901ffa101018801107901ffa101018801117901ffa101018801127901ffa101018801137901ffa101018801147901ffa101018801157901ffa101018801167901ffa101018801177901ffa101018801187901ffa101018801197901ffa1010188011a7901ffa1010188011b7901ffa1010188011c7901ffa1010188011d7901ffa1010188011e7901ffa1010188011f7901ffa101018801207901ffa101018801217901ffa101018801227901ffa101018801237901ffa101018801247901ffa10101888c017c88a820e29c9c180c6279b0b02abd6a1801c7c04082cf486ec027aa13515e4f3884bb6b88018a8601bb88739301de880102798b01608876769393019688757601cc8763006a6701d58601bb8868aa20bed5fe7c6a43a11e4d7dbe4293f6aa2eeb65025b5f78a518fdd7447ed2ccc55e882627446f6d696e696f6e2720697320616e20696d706f7274616e7420646f63756d656e74617279a7143a4e3aedaf36ced1a17af38a73fbc0cd
...
OP_DEPTH 24 OP_EQUALVERIFY 01 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 02 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 03 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 04 OP_PICK ff O

**Fallback:** If we take the pkscript and paste it in the "Assembly" tab of this online BTC IDE, we get the following script: Click to expand However, if we run it, we get a failure for the first operation: OP_DEPTH 24 OP_EQUALVERIFY.

### exploitation: Solution (command 2)

We visit the attached website and find details of a transaction transferring 161500.99966998 BTC between two entities. The most significant detail on the page is the following sequence which is marked as a "Pkscript": Bitcoin uses a scripting system for transactions. Forth-like, Script is simple, stack-based, and processed from left to right. It is intentionally not Turing-complete, with no loops. A script is essentially a list of instructions recorded with each transaction that describe how the

Documented artifact:
49
4e
54
45
4e
54
7b
31
5f
57
69
35
68
5f
69
64
5f
62
30
75
67
68
74
5f
62
74
63
5f
69
6e
5f
32
6f
31
32
7d

**Expected:** 7401248801017901ffa101018801027901ffa101018801037901ffa101018801047901ffa101018801057901ffa101018801067901ffa101018801077901ffa101018801087901ffa101018801097901ffa1010188010a7901ffa1010188010b7901ffa1010188010c7901ffa1010188010d7901ffa1010188010e7901ffa1010188010f7901ffa101018801107901ffa101018801117901ffa101018801127901ffa101018801137901ffa101018801147901ffa101018801157901ffa101018801167901ffa101018801177901ffa101018801187901ffa101018801197901ffa1010188011a7901ffa1010188011b7901ffa1010188011c7901ffa1010188011d7901ffa1010188011e7901ffa1010188011f7901ffa101018801207901ffa101018801217901ffa101018801227901ffa101018801237901ffa101018801247901ffa10101888c017c88a820e29c9c180c6279b0b02abd6a1801c7c04082cf486ec027aa13515e4f3884bb6b88018a8601bb88739301de880102798b01608876769393019688757601cc8763006a6701d58601bb8868aa20bed5fe7c6a43a11e4d7dbe4293f6aa2eeb65025b5f78a518fdd7447ed2ccc55e882627446f6d696e696f6e2720697320616e20696d706f7274616e7420646f63756d656e74617279a7143a4e3aedaf36ced1a17af38a73fbc0cd
...
OP_DEPTH 24 OP_EQUALVERIFY 01 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 02 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 03 OP_PICK ff OP_LESSTHANOREQUAL 01 OP_EQUALVERIFY 04 OP_PICK ff O

**Fallback:** If we take the pkscript and paste it in the "Assembly" tab of this online BTC IDE, we get the following script: Click to expand However, if we run it, we get a failure for the first operation: OP_DEPTH 24 OP_EQUALVERIFY.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_IntentCTF/BTC.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_IntentCTF/BTC.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
