# Xamarin Apps

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FE92FFF994C61838`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/xamarin-apps.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/xamarin-apps.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Xamarin is an open-source platform designed for developers to build apps for iOS, Android, and Windows using the .NET and C# frameworks. This platform offers access to numerous tools and extensions to create modern applications efficiently.

## Concept

Dynamic analysis involves checking for SSL pinning and using tools like Fridax for runtime modifications of the .NET binary in Xamarin apps. Frida scripts are available to bypass root detection or SSL pinning, enhancing analysis capabilities. Other interesting Frida scripts: xamarin-antiroot xamarin-root-detect-bypass Frida-xamarin-unpin

## Objective

Reproduce the documented solution for Xamarin Apps and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Extracting dll Files from APK/IPA
- Extracting dll Files from APK/IPA (command 2)

## Tools

python, file, frida

## Phases

### exfiltration: Extracting dll Files from APK/IPA

To access the assemblies in an APK/IPA, unzip the file and explore the assemblies directory. For Android, tools like XamAsmUnZ and xamarin-decompress can uncompress dll files. For assembly blobs in Android, pyxamstore can unpack them. iOS dll files are readily accessible for decompilation, revealing significant portions of the application code, which often shares a common base across different platforms.

```bash
python3 xamarin-decompress.py -o /path/to/decompressed/apk
```

**Expected:** revealing significant portions of the application code, which often shares a common base across different platforms.

### exfiltration: Extracting dll Files from APK/IPA (command 2)

To access the assemblies in an APK/IPA, unzip the file and explore the assemblies directory. For Android, tools like XamAsmUnZ and xamarin-decompress can uncompress dll files. For assembly blobs in Android, pyxamstore can unpack them. iOS dll files are readily accessible for decompilation, revealing significant portions of the application code, which often shares a common base across different platforms.

```bash
pyxamstore unpack -d /path/to/decompressed/apk/assemblies/
```

**Expected:** revealing significant portions of the application code, which often shares a common base across different platforms.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/xamarin-apps.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/xamarin-apps.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
