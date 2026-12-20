# droids1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C3DB37C55DC96A7`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Reverse_Engineering/droids1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/droids1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** picoCTF
**Difficulty:** hard

## Description

Challenge link: https://learn.cylabacademy.org/library/14

## Concept

Challenge link: https://learn.cylabacademy.org/library/14

## Objective

Reproduce the documented solution for droids1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Identify the SDK-version
- Find the password

## Tools

strings, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/14

**Expected:** Level: Hard
Tags: picoCTF 2019, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JASON

Description:
Find the pass, get the flag. Check out this file.

Hints:
1. Try using apktool and an emulator
2. https://ibotpeaches.github.io/Apktool/
3. https://developer.android.com/studio

### analysis: Identify the SDK-version

First let's check the SDK-version from the AndroidManifest.xml file: We can see from the manifest file that the application uses SDK-version 29.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Droids1]
└─$ apktool decode -o one one.apk
Picked up _JAVA_OPTIONS: -Dawt.useSystemAAFontSettings=on -Dswing.aatext=true
I: Using Apktool 2.7.0-dirty on one.apk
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

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Droids1]
└─$ cat one/AndroidManifest.xml
```

### analysis: Find the password

Now we need to find the password. The password opossum from the file one/res/values/strings.xml looks promising.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Droids1]
└─$ grep -iR password one
one/res/values/public.xml:    
one/res/values/strings.xml:    opossum
one/smali/androidx/appcompat/widget/AppCompatTextHelper.smali:    instance-of v9, v9, Landroid/text/method/PasswordTransformationMethod;
one/smali/androidx/core/view/accessibility/AccessibilityNodeInfoCompat.smali:.method public isPassword()Z
one/smali/androidx/core/view/accessibility/AccessibilityNodeInfoCompat.smali:    invoke-virtual {v0}, Landroid/view/accessibility/AccessibilityNodeInfo;->isPassword()Z
one/smali/androidx/core/view/accessibility/AccessibilityNodeInfoCompat.smali:.method public setPassword(Z)V
one/smali/androidx/core/view/accessibility/AccessibilityNodeInfoCompat.smali:    .param p1, "password"    # Z
one/smali/androidx/core/view/accessibility/AccessibilityNodeInfoCompat.smali:    invoke-virtual {v0, p1}, Landroid/view/accessibility/AccessibilityNodeInfo;->setPassword(Z)V
one/smali/androidx/core/view/accessibility/AccessibilityNodeInfoCompat.smali:    const-string v2, "; password: "
one/smali/androidx/core/view/accessibility/AccessibilityNodeInfoCompat.smali:    invoke-virtual {p0}, Landroidx/core/view/accessibility/AccessibilityNodeInfoCompat;->isPassword()Z
one/smali/androidx/core/view/accessibility/AccessibilityRecordCompat.smali:.method public isPassword()Z
one/smali/androidx/core/view/accessibility/AccessibilityRecordCompat.smali:    invoke-virtual {v0}, Landroid/view/accessibility/AccessibilityRecord;->isPassword()Z
one/smali/androidx/core/view/accessibility/AccessibilityRecordCompat.smali:.method public setPassword(Z)V
one/smali/androidx/core/view/accessibility/AccessibilityRecordCompat.smali:    .param p1, "isPassword"    # Z
one/smali/androidx/core/view/accessibility/AccessibilityRecordCompat.smali:    invoke-virtual {v0, p1}, Landroid/view/accessibility/AccessibilityRecord;->setPassword(Z)V
one/smali/androidx/core/widget/TextViewCompat.smali:    instance-of v0, v0, Landroid/text/method/PasswordTransformationMethod;
one/smali/androidx/customview/widget/ExploreByTouchHelper.smali:    invoke-virtual {v1}, Landroidx/core/view/accessibility/AccessibilityNodeInfoCompat;->isPassword()Z
one/smali/androidx/customview/widget/ExploreByTouchHelper.smali:    invoke-virtual {v0, v2}, Landroid/view/accessibility/AccessibilityEvent;->setPassword(Z)V
one/smali/com/hellocmu/picoctf/FlagstaffHill.smali:    .local v0, "password":Ljava/lang/String;
one/smali/com/hellocmu/picoctf/R$string.smali:.field public static final password:I = 0x7f0b002f
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Reverse_Engineering/droids1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/droids1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
