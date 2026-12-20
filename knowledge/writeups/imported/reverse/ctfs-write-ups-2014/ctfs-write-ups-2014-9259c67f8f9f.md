# ASIS Cyber Security Contest Finals 2014: Numdroid

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C53289C5DC895A41`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/numdroid/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/numdroid/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc numdroid unxz numdroid Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: numdroid is actually an Android application package file; feel free to rename it to numdroid.apk. *.apk files are essentially ZIP files with a different extension. Extracting it reveals (among other things) a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar:

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc numdroid unxz numdroid Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: numdroid is actually an Android application package file; feel free to rename it to numdroid.apk. *.apk files are essentially ZIP files with a different extension. Extracting it reveals (among other things) a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar:

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Numdroid and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc numdroid unxz numdroid Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: numdroid is actually an Android application package file; feel free to rename it to numdroid.apk. *.apk files are essentially ZIP files with a different extension. Extracting it reveals (among other things) a classes.dex file. *.dex files are compiled Android applic

```bash
file numdriod_b6394a5e1c13c263bf59397968ef0340
numdriod_b6394a5e1c13c263bf59397968ef0340: xz compressed data
```

**Expected:** reveals (among other things) a classes.

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc numdroid unxz numdroid Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: numdroid is actually an Android application package file; feel free to rename it to numdroid.apk. *.apk files are essentially ZIP files with a different extension. Extracting it reveals (among other things) a classes.dex file. *.dex files are compiled Android applic

```bash
7z x numdriod_b6394a5e1c13c263bf59397968ef0340
```

**Expected:** reveals (among other things) a classes.

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc numdroid unxz numdroid Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: numdroid is actually an Android application package file; feel free to rename it to numdroid.apk. *.apk files are essentially ZIP files with a different extension. Extracting it reveals (among other things) a classes.dex file. *.dex files are compiled Android applic

```bash
file numdroid
numdroid: Zip archive data, at least v2.0 to extract
```

**Expected:** reveals (among other things) a classes.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/numdroid/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/numdroid/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
