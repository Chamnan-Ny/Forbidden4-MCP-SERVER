# nullcon HackIM : Crypto Question 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2D0ABCB2E8CB57A4`
> Repository: ctfs/write-ups-2016
> Original path: nullcon-hackim-2016/crypto/crypto-3-400/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/nullcon-hackim-2016/crypto/crypto-3-400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Nullcon Hackim 2016
**Difficulty:** 

## Description

by steelsoldat Crypto 3: We're given a text file that we can't read 'AncientSecretsOfTheKamaSutra.txt' Upon googling the name of the text file we *come* up with a 1997 Adult Film. The hints tell us someone was dead over a couch, but luckily you dont need to watch the porno to find out if that is a scene in the film. I began xoring the contents of the text file with various star names(first with in-film names) then converting the reverting hex to ascii Upon xoring with 'Jeanna Fine' we get a huge block of hex that turns into the following ASCII

## Concept

by steelsoldat Crypto 3: We're given a text file that we can't read 'AncientSecretsOfTheKamaSutra.txt' Upon googling the name of the text file we *come* up with a 1997 Adult Film. The hints tell us someone was dead over a couch, but luckily you dont need to watch the porno to find out if that is a scene in the film. I began xoring the contents of the text file with various star names(first with in-film names) then converting the reverting hex to ascii Upon xoring with 'Jeanna Fine' we get a huge block of hex that turns into the following ASCII

## Objective

Reproduce the documented solution for nullcon HackIM : Crypto Question 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

netcat, file

## Phases

### analysis: Write-up

by steelsoldat Crypto 3: We're given a text file that we can't read 'AncientSecretsOfTheKamaSutra.txt' Upon googling the name of the text file we *come* up with a 1997 Adult Film. The hints tell us someone was dead over a couch, but luckily you dont need to watch the porno to find out if that is a scene in the film. I began xoring the contents of the text file with various star names(first with in-film names) then converting the reverting hex to ascii Upon xoring with 'Jeanna Fine' we get a huge

Documented artifact:
¥ÚÜ~ck'M(/MGo/XN3B s$Fp g
©ÖÓ$Go`j=In\,@Fjh {)pj they want 4@$me#aGbrJe{/:HÑØgb`|DC-L C ^'ck$"j`Go/b!U,m
Ktzrjû_knN
^yj/!IÑØxdjb
6B h@,Ab.$yc,{cA}ÑÓ@&x
[lj ckibrar9sge}$©ÖÓWKn}DVûÑØGo/ÑÜÏùÔJcKkKEio;\(/MGofÑÜDx,|nGor+\{nKc[lj D 
N'XtrÑÓ#nCFxw
+T&M(#JPrNx|/)RÏùÔco¥ÚÜN4DnjõØFickeWÚ÷rj ÞK'¥ÚÜGl*Bt pFe @

**Expected:** a5dadc7e636b274d282f4d476f2f58104e33422073241946702067020ca9d6d324476f606a3d496e5c2c0340466a68207b29030f706a1620746865792077616e74203440246d652361124762720f184a657b2f3a4886d1d86762607c44432d4c7f207f43205e27636b2422036a60476f2f6221552c086d0a4b0f747a726a8e9ffb5f6b6e4e1c5e796a2f214986d1d878646a62160b36427f2068402c41622e2479632c7b63417d8ed1d3402608780b0f5b6c6a20636b6962726172390f7367657d24a9d6d3574b6e7d44568e9ffb86d1d8476f2f81d1dccff9d44a634b6b4b45696f3b5c282f4d476f6681d1dc44782c7c6e476f722b5c7b6e4b63020f5b6c6a2044200b4e27581a74728ed1d3236e433c5a8af5d88ed1d3630a7e86d1d8a5dadc6364662f010f7363a5dadc1d04712f4186d1d85f204973696c2a2242676840722f792754cff9d4742021416766658e9ffb7c81daf76a6663646d4b2c7b676e56618ed1d353214d754442a5dadc6a742fcff9d481daf74e8ed1d37c313e4678770a2b54264d28234a1050724e787c2f2952cff9d4636fa5dadc17044e34446e6a8af5d84669636b651f5781daf7726a2081de9d084b277fa5dadc05476c2a4274207002466520400a074228537e5f374627738e9ffb00568af5d87473208e9ffb274c2c488aded3054f360773686107037c6f2b

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `nullcon-hackim-2016/crypto/crypto-3-400/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/nullcon-hackim-2016/crypto/crypto-3-400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
