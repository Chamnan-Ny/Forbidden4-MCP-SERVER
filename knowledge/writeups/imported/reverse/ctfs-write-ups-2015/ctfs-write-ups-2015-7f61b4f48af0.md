# PoliCTF 2015: Crack Me If You Can

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-58E4146C8063A2D3`
> Repository: ctfs/write-ups-2015
> Original path: polictf-2015/reversing/crack-me-if-you-can/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/polictf-2015/reversing/crack-me-if-you-can/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Polictf 2015
**Difficulty:** 

## Description

by polym Keywords: Android Application (.apk) This writeup is based on the following writeups: (Use of python script) (Run application in debugger) We are given an GPG-encrypted file, which we decrypt using gpg: We extract the resulting gzipped tar archive using tar to get an Android application: I decompile the APK using a combination of apktool (for the resources) and jadx (for a better source code): First, we have a look at the AndroidManifest.xml, in which we find the EntryPoint for our Android Application: it.polictf2015.LoginActivity (Look for the activity with the android.intent.action.MAIN action). Since the Manifest does not reveal any other interesting services or applications, we

## Concept

by polym Keywords: Android Application (.apk) This writeup is based on the following writeups: (Use of python script) (Run application in debugger) We are given an GPG-encrypted file, which we decrypt using gpg: We extract the resulting gzipped tar archive using tar to get an Android application: I decompile the APK using a combination of apktool (for the resources) and jadx (for a better source code): First, we have a look at the AndroidManifest.xml, in which we find the EntryPoint for our Android Application: it.polictf2015.LoginActivity (Look for the activity with the android.intent.action.MAIN action). Since the Manifest does not reveal any other interesting services or applications, we

## Objective

Reproduce the documented solution for PoliCTF 2015: Crack Me If You Can and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, strings, file, john, jadx

## Phases

### analysis: Write-up

by polym Keywords: Android Application (.apk) This writeup is based on the following writeups: (Use of python script) (Run application in debugger) We are given an GPG-encrypted file, which we decrypt using gpg: We extract the resulting gzipped tar archive using tar to get an Android application: I decompile the APK using a combination of apktool (for the resources) and jadx (for a better source code): First, we have a look at the AndroidManifest.xml, in which we find the EntryPoint for our Andr

```bash
gpg --output crack-me-if-you-can_d4e396383e3f64ec7698efaf42f7f32b.tar.gz --decrypt crack-me-if-you-can_d4e396383e3f64ec7698efaf42f7f32b.tar.gz.gpg
gpg: AES256 encrypted data
Enter passphrase:
```

**Expected:** reveal any other interesting services or applications, we head right to the Main Activity.

### analysis: Write-up (command 2)

by polym Keywords: Android Application (.apk) This writeup is based on the following writeups: (Use of python script) (Run application in debugger) We are given an GPG-encrypted file, which we decrypt using gpg: We extract the resulting gzipped tar archive using tar to get an Android application: I decompile the APK using a combination of apktool (for the resources) and jadx (for a better source code): First, we have a look at the AndroidManifest.xml, in which we find the EntryPoint for our Andr

```bash
tar xvf crack-me-if-you-can_d4e396383e3f64ec7698efaf42f7f32b.tar.gz
x crack-me-if-you-can/
x crack-me-if-you-can/crack-me-if-you-can.apk
file crack-me-if-you-can/crack-me-if-you-can.apk
crack-me-if-you-can/crack-me-if-you-can.apk: Zip archive data, at least v2.0 to extract
```

**Expected:** reveal any other interesting services or applications, we head right to the Main Activity.

### analysis: Write-up (command 3)

by polym Keywords: Android Application (.apk) This writeup is based on the following writeups: (Use of python script) (Run application in debugger) We are given an GPG-encrypted file, which we decrypt using gpg: We extract the resulting gzipped tar archive using tar to get an Android application: I decompile the APK using a combination of apktool (for the resources) and jadx (for a better source code): First, we have a look at the AndroidManifest.xml, in which we find the EntryPoint for our Andr

```bash
apktool d crack-me-if-you-can.apk
jadx --show-bad-code --deobf crack-me-if-you-can.apk > out.log
```

**Expected:** reveal any other interesting services or applications, we head right to the Main Activity.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `polictf-2015/reversing/crack-me-if-you-can/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/polictf-2015/reversing/crack-me-if-you-can/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
