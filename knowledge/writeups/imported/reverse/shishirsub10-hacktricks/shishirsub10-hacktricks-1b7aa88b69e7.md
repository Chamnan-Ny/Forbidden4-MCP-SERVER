# Extracting Entitlements from Compiled Application

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2AF81504DAD8AF3E`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/ios-pentesting/extracting-entitlements-from-compiled-application.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/ios-pentesting/extracting-entitlements-from-compiled-application.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** Unknown
**Difficulty:** 

## Description

When dealing with an app's IPA or an installed app on a jailbroken device, finding .entitlements files or the embedded.mobileprovision file directly may not be possible. However, entitlements property lists can still be extracted from the app binary, following the procedures outlined in the "iOS Basic Security Testing" chapter, particularly the "Acquiring the App Binary" section. Even with encrypted binaries, certain steps can be employed to extract these files. Should these steps fail, tools such as Clutch (if compatible with the iOS version), frida-ios-dump, or similar utilities may be required to decrypt and extract the app.

## Concept

When dealing with an app's IPA or an installed app on a jailbroken device, finding .entitlements files or the embedded.mobileprovision file directly may not be possible. However, entitlements property lists can still be extracted from the app binary, following the procedures outlined in the "iOS Basic Security Testing" chapter, particularly the "Acquiring the App Binary" section. Even with encrypted binaries, certain steps can be employed to extract these files. Should these steps fail, tools such as Clutch (if compatible with the iOS version), frida-ios-dump, or similar utilities may be required to decrypt and extract the app.

## Objective

Reproduce the documented solution for Extracting Entitlements from Compiled Application and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Extracting the Entitlements Plist from the App Binary
- Extracting the Entitlements Plist from the App Binary** (command 2)
- Extracting the Entitlements Plist from the App Binary** (command 3)

## Tools

strings, file, binwalk, radare2, frida

## Phases

### exfiltration: **Extracting the Entitlements Plist from the App Binary**

With the app binary accessible on a computer, binwalk can be utilized to extract all XML files. The command below demonstrates how to do so: Alternatively, radare2 can be used to quietly run a command and exit, searching for all strings in the app binary that contain "PropertyList": Both methods, binwalk and radare2, enable the extraction of plist files, with an inspection of the first one (0x0015d2a4) revealing a successful recovery of the original entitlements file from Telegram. For app binar

```bash
binwalk -e -y=xml ./Telegram\ X

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
1430180       0x15D2A4        XML document, version: "1.0"
1458814       0x16427E        XML document, version: "1.0"
```

**Expected:** revealing a successful recovery of the original entitlements file from Telegram.

### exfiltration: **Extracting the Entitlements Plist from the App Binary** (command 2)

With the app binary accessible on a computer, binwalk can be utilized to extract all XML files. The command below demonstrates how to do so: Alternatively, radare2 can be used to quietly run a command and exit, searching for all strings in the app binary that contain "PropertyList": Both methods, binwalk and radare2, enable the extraction of plist files, with an inspection of the first one (0x0015d2a4) revealing a successful recovery of the original entitlements file from Telegram. For app binar

```bash
r2 -qc 'izz~PropertyList' ./Telegram\ X

0x0015d2a4 ascii ...
0x0016427d ascii H...
```

**Expected:** revealing a successful recovery of the original entitlements file from Telegram.

### exfiltration: **Extracting the Entitlements Plist from the App Binary** (command 3)

With the app binary accessible on a computer, binwalk can be utilized to extract all XML files. The command below demonstrates how to do so: Alternatively, radare2 can be used to quietly run a command and exit, searching for all strings in the app binary that contain "PropertyList": Both methods, binwalk and radare2, enable the extraction of plist files, with an inspection of the first one (0x0015d2a4) revealing a successful recovery of the original entitlements file from Telegram. For app binar

```bash
grep -a -A 5 'PropertyList' /var/containers/Bundle/Application/...
```

**Expected:** revealing a successful recovery of the original entitlements file from Telegram.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/ios-pentesting/extracting-entitlements-from-compiled-application.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/ios-pentesting/extracting-entitlements-from-compiled-application.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
