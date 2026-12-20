# timer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3675714000FF9002`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Reverse_Engineering/timer.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/timer.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/381 There are several ways to solve this challenge. Here are two solutions presented in increasing difficulty.

## Concept

Challenge link: https://learn.cylabacademy.org/library/381 There are several ways to solve this challenge. Here are two solutions presented in increasing difficulty.

## Objective

Reproduce the documented solution for timer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Grepping for the flag solution
- Decompiling with JADX-GUI solution

## Tools

file, jadx

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/381 There are several ways to solve this challenge. Here are two solutions presented in increasing difficulty.

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, Reverse Engineering, android
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL
 
Description:
You will find the flag after analysing this apk

Download here.
 
Hints:
1. Decompile
2. mobsf or jadx

### flag_recovery: Grepping for the flag solution

APK-files are simply a Zip-file and can be unpacked with a tool such as 7-Zip. Unpack the APK-file) and then just use grep recursively on all the unpacked files As you can see the flag was present in two different files.

```bash
Z:\CTFs\picoCTF\picoCTF_2023\Reverse_Engineering\timer\timer>grep -iR picoCTF *
apktool.yml:  versionName: <REDACTED_FLAG>
smali_classes3/com/example/timer/BuildConfig.smali:.field public static final VERSION_NAME:Ljava/lang/String; = "<REDACTED_FLAG>"
```

### exploitation: Decompiling with JADX-GUI solution

A more sofisticated solution is to decompile the APK-file with Jadx-GUI and study the decompiled code. Since the APK-file contains a lot of files, the fastest way to find the flag is to use the 'Text search' feature. It is available both in the Navigation-menu and as a button on the tool bar. In this case, searching for picoCTF just gives you one hit, in com.example.timer.BuildConfig For additional information, please see the references below.

```c
package com.example.timer;

/* loaded from: classes3.dex */
public final class BuildConfig {
    public static final String APPLICATION_ID = "com.example.timer";
    public static final String BUILD_TYPE = "debug";
    public static final boolean DEBUG = Boolean.parseBoolean("true");
    public static final int VERSION_CODE = 1;
    public static final String VERSION_NAME = "<REDACTED_FLAG>";
}
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Reverse_Engineering/timer.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/timer.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
