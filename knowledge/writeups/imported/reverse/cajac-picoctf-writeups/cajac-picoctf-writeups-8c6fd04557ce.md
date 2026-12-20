# droids0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD07E87566063E05`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Reverse_Engineering/droids0.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/droids0.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** picoCTF
**Difficulty:** hard

## Description

Challenge link: https://learn.cylabacademy.org/library/11

## Concept

Challenge link: https://learn.cylabacademy.org/library/11

## Objective

Reproduce the documented solution for droids0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solutions

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/11

**Expected:** Level: Hard
Tags: picoCTF 2019, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JASON

Description:
Where do droid logs go. Check out this file.

Hints:
1. Try using an emulator or device
2. https://developer.android.com/studio

### exploitation: Solutions

First let's check the SDK-version from the AndroidManifest.xml file: We can see from the manifest file that the application uses SDK-version 29. Then open the zero.apk file in Android Studio. I selected the Profile or Debug APK option. Now, we run/emulate the application on a virtual device with SDK-version 29. My virtual device was a Pixel_3_XL_API_29 device. Select Run 'zero' from the Run-menu in Android Studio. I had a lot of trouble getting Android Studio to understand I wanted to use SDK-ve

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Droids0]
└─$ apktool decode -o zero zero.apk
Picked up _JAVA_OPTIONS: -Dawt.useSystemAAFontSettings=on -Dswing.aatext=true
I: Using Apktool 2.7.0-dirty on zero.apk
I: Loading resource table...
I: Decoding AndroidManifest.xml with resources...
I: Loading resource table from file: /home/kali/.local/share/apktool/framework/1.apk
I: Regular manifest package...
I: Decoding file-resources...
I: Decoding values */* XMLs...
I: Baksmaling classes.dex...
I: Copying assets and libs...
I: Copying unknown files...
I: Copying original files...

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Droids0]
└─$ cat zero/AndroidManifest.xml
```

**Expected:** SDK not found
Failed to find Android target '29'
Install missing platform and fix project

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Reverse_Engineering/droids0.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/droids0.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
