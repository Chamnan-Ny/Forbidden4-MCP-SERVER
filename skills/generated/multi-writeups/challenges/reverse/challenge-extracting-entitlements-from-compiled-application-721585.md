---
id: challenge-extracting-entitlements-from-compiled-application-721585
name: Extracting Entitlements from Compiled Application
description: When dealing with an app's IPA or an installed app on a jailbroken device, finding .entitlements files or the embedded.mobileprovision file directly may not be possible. However, entitlements property lists can still be extracted from the app binary, following the procedures outlined in the "iOS Basic Security Testing" chapter, particularly the "Acquiring the App Binary" section. Even with encrypted binaries, certain steps can be employed to extract these files. Should these steps fail, tools such as Clutch (if compatible with the iOS version), frida-ios-dump, or similar utilities may be requi
category: reverse
triggers: [extracting entitlements from compiled application, android_reversing, unknown, extracting, entitlements, compiled, application]
tools: [strings, file, binwalk, radare2, frida]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-1b7aa88b69e7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Extracting Entitlements from Compiled Application

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-1b7aa88b69e7.json` (`TECH-2AF81504DAD8AF3E`)
**Source validation:** `imported`

## When to use

- Extracting Entitlements from Compiled Application
- android_reversing
- Unknown

## Steps

### 1. **Extracting the Entitlements Plist from the App Binary**

With the app binary accessible on a computer, binwalk can be utilized to extract all XML files. The command below demonstrates how to do so: Alternatively, radare2 can be used to quietly run a command and exit, searching for all strings in the app binary that contain "PropertyList": Both methods, binwalk and radare2, enable the extraction of plist files, with an inspection of the first one (0x0015d2a4) revealing a successful recovery of the original entitlements file from Telegram. For app binar

```bash
binwalk -e -y=xml ./Telegram\ X

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
1430180       0x15D2A4        XML document, version: "1.0"
1458814       0x16427E        XML document, version: "1.0"
```

**Expected:** revealing a successful recovery of the original entitlements file from Telegram.

### 2. **Extracting the Entitlements Plist from the App Binary** (command 2)

With the app binary accessible on a computer, binwalk can be utilized to extract all XML files. The command below demonstrates how to do so: Alternatively, radare2 can be used to quietly run a command and exit, searching for all strings in the app binary that contain "PropertyList": Both methods, binwalk and radare2, enable the extraction of plist files, with an inspection of the first one (0x0015d2a4) revealing a successful recovery of the original entitlements file from Telegram. For app binar

```bash
r2 -qc 'izz~PropertyList' ./Telegram\ X

0x0015d2a4 ascii ...
0x0016427d ascii H...
```

**Expected:** revealing a successful recovery of the original entitlements file from Telegram.

### 3. **Extracting the Entitlements Plist from the App Binary** (command 3)

With the app binary accessible on a computer, binwalk can be utilized to extract all XML files. The command below demonstrates how to do so: Alternatively, radare2 can be used to quietly run a command and exit, searching for all strings in the app binary that contain "PropertyList": Both methods, binwalk and radare2, enable the extraction of plist files, with an inspection of the first one (0x0015d2a4) revealing a successful recovery of the original entitlements file from Telegram. For app binar

```bash
grep -a -A 5 'PropertyList' /var/containers/Bundle/Application/...
```

**Expected:** revealing a successful recovery of the original entitlements file from Telegram.

## Placeholders to review

`DECIMAL`, `HEXADECIMAL`, `DESCRIPTION`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
