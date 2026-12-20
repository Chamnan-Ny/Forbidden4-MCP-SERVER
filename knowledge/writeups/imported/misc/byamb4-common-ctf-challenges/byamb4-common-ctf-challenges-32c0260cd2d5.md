# Mobile

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4D44540A88FB735`
> Repository: ByamB4/Common-CTF-Challenges
> Original path: mobile/README.md
> Source: https://github.com/ByamB4/Common-CTF-Challenges/blob/fa3d3f5fd43e723c163ef2fe568c6c724091745f/mobile/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Common CTF Challenges
**Difficulty:** 

## Description

Pull or rebuild the APK quickly (adb + apktool) and re-sign before installing. Use Frida for runtime hooks; start the server on device/emulator and attach with frida-ps -Uai. For React Native/Hermes bundles, disassemble/decompile with hermes-dec to recover JS.

## Concept

Pull or rebuild the APK quickly (adb + apktool) and re-sign before installing. Use Frida for runtime hooks; start the server on device/emulator and attach with frida-ps -Uai. For React Native/Hermes bundles, disassemble/decompile with hermes-dec to recover JS.

## Objective

Reproduce the documented solution for Mobile and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- APK rebuild and resign
- Split APKs (.apks)
- Hermes bytecode (React Native)

## Tools

burpsuite, python, git, frida

## Phases

### analysis: APK rebuild and resign

Perform the documented APK rebuild and resign step.

Documented artifact:
keytool -genkey -v -keystore key.jks -keyalg RSA -keysize 2048 -validity 10000 -alias chall
apktool d app.apk
apktool b app -o updated.apk
apksigner sign --ks key.jks updated.apk
# alternative signer: https://github.com/patrickfav/uber-apk-signer

### analysis: Split APKs (.apks)

Perform the documented Split APKs (.apks) step.

```bash
unzip app.apks -d apks
adb install-multiple ./apks/*.apk
```

### analysis: Hermes bytecode (React Native)

Perform the documented Hermes bytecode (React Native) step.

```bash
git clone https://github.com/P1sec/hermes-dec
cd hermes-dec && python3 setup.py install
python3 hbc_disassembler.py index.android.bundle disassembled_hermes
python3 hbc_decompiler.py index.android.bundle decompiled_hermes
```

## Source

- Repository: `ByamB4/Common-CTF-Challenges`
- Path: `mobile/README.md`
- Commit: `fa3d3f5fd43e723c163ef2fe568c6c724091745f`
- URL: https://github.com/ByamB4/Common-CTF-Challenges/blob/fa3d3f5fd43e723c163ef2fe568c6c724091745f/mobile/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
