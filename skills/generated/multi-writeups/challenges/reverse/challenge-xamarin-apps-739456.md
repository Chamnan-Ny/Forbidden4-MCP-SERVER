---
id: challenge-xamarin-apps-739456
name: Xamarin Apps
description: Xamarin is an open-source platform designed for developers to build apps for iOS, Android, and Windows using the .NET and C# frameworks. This platform offers access to numerous tools and extensions to create modern applications efficiently.
category: reverse
triggers: [xamarin apps, decompilation, unknown, xamarin, apps]
tools: [python, file, frida]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-d7b603bab442
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Xamarin Apps

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-d7b603bab442.json` (`TECH-FE92FFF994C61838`)
**Source validation:** `imported`

## When to use

- Xamarin Apps
- decompilation
- Unknown

## Steps

### 1. Extracting dll Files from APK/IPA

To access the assemblies in an APK/IPA, unzip the file and explore the assemblies directory. For Android, tools like XamAsmUnZ and xamarin-decompress can uncompress dll files. For assembly blobs in Android, pyxamstore can unpack them. iOS dll files are readily accessible for decompilation, revealing significant portions of the application code, which often shares a common base across different platforms.

```bash
python3 xamarin-decompress.py -o /path/to/decompressed/apk
```

**Expected:** revealing significant portions of the application code, which often shares a common base across different platforms.

### 2. Extracting dll Files from APK/IPA (command 2)

To access the assemblies in an APK/IPA, unzip the file and explore the assemblies directory. For Android, tools like XamAsmUnZ and xamarin-decompress can uncompress dll files. For assembly blobs in Android, pyxamstore can unpack them. iOS dll files are readily accessible for decompilation, revealing significant portions of the application code, which often shares a common base across different platforms.

```bash
pyxamstore unpack -d /path/to/decompressed/apk/assemblies/
```

**Expected:** revealing significant portions of the application code, which often shares a common base across different platforms.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
