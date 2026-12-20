# InfeXion 3/4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37AD46EE947E348F`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Reverse/InfeXion_3/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Reverse/InfeXion_3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

A powershell script named vidyud.jpg appears to have been executed on the victim's machine. Find the next step in the infection chain! Warning : This series of challenges contains real world malware. Do not execute it on your host, use a VM !! The flag corresponds to the name of technique and the method name for hiding the malicious process, e.g. <REDACTED_FLAG>. Format : <REDACTED_FLAG> Author : xanhacks

## Concept

A powershell script named vidyud.jpg appears to have been executed on the victim's machine. Find the next step in the infection chain! Warning : This series of challenges contains real world malware. Do not execute it on your host, use a VM !! The flag corresponds to the name of technique and the method name for hiding the malicious process, e.g. <REDACTED_FLAG>. Format : <REDACTED_FLAG> Author : xanhacks

## Objective

Reproduce the documented solution for InfeXion 3/4 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up

## Tools

file, cyberchef

## Phases

### analysis: Write Up

From the previous step, we know that the powershell file at https://files.catbox.moe/vidyud.jpg will be executed. Here is the content of the file: The two variables contains: $uiououououououououoououo: A .NET PE in base64. $cbbzqwqwqqwqwwqw: A .NET PE in decimal. The first PE will run the second one using a technique called Process Hollowing under the legitimate process RegAsm. It is used to hide the malicious process behind a legit one. We can use CyberChef to extract the two PE from the powers

**Expected:** [Byte[]]$uiououououououououoououo=[System.Convert]::FromBase64String('TVqQAAMAA...AAAAAA==');
[Byte[]]$cbbzqwqwqqwqwwqw=(77,90,144,...,0,0,0,0,0);
[Reflection.Assembly]::Load($uiououououououououoououo).GetType('Hhd95inlxpu7aiKwB3.Erc4ahc0TZJlqBWO9w').GetMethod('rdgUsOpw7').Invoke($null,[object[]] ('C:\Windows\Microsoft.NET\Framework\v2.0.50727\RegAsm.exe',$cbbzqwqwqqwqwwqw))

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Reverse/InfeXion_3/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Reverse/InfeXion_3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
