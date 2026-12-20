# WhiteHat Grand Prix Qualification Round 2015: Sa Pa

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-145AF338C14FC99C`
> Repository: ctfs/write-ups-2015
> Original path: whitehat-grand-prix-qualification-2015/forensics/sa-pa/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/whitehat-grand-prix-qualification-2015/forensics/sa-pa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Whitehat Grand Prix Qualification 2015
**Difficulty:** 

## Description

by polym This writeup is based on a writeup by Tin . Note: This writeup is work in progress and not really finished :/ We are given a zip archive that contains a PE executable: Using an online Windows exectuable sandbox such as malwr or reverse.it/hybrid-analysis.com, we see that the exe contains several .pyd files, which are just executables made from python code TODO: Extract pyd files from exe -- help if you know how to do this :) After extracting the pyd files, we can decompile them, e.g. using a python decompiler. Inside one of these decompiled python files, we find a HTTP GET request call to {target_ip}. By tracking this IP on sites such as virustotal, we find two malware analysis r

## Concept

by polym This writeup is based on a writeup by Tin . Note: This writeup is work in progress and not really finished :/ We are given a zip archive that contains a PE executable: Using an online Windows exectuable sandbox such as malwr or reverse.it/hybrid-analysis.com, we see that the exe contains several .pyd files, which are just executables made from python code TODO: Extract pyd files from exe -- help if you know how to do this :) After extracting the pyd files, we can decompile them, e.g. using a python decompiler. Inside one of these decompiled python files, we find a HTTP GET request call to {target_ip}. By tracking this IP on sites such as virustotal, we find two malware analysis r

## Objective

Reproduce the documented solution for WhiteHat Grand Prix Qualification Round 2015: Sa Pa and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

curl, python, file

## Phases

### analysis: Write-up

by polym This writeup is based on a writeup by Tin . Note: This writeup is work in progress and not really finished :/ We are given a zip archive that contains a PE executable: Using an online Windows exectuable sandbox such as malwr or reverse.it/hybrid-analysis.com, we see that the exe contains several .pyd files, which are just executables made from python code TODO: Extract pyd files from exe -- help if you know how to do this :) After extracting the pyd files, we can decompile them, e.g. us

```bash
+bash-4.3$ file for150_1fde98abea2f9b392522fd48016b24e4
for150_1fde98abea2f9b392522fd48016b24e4: Zip archive data, at least v2.0 to extract
7z x for150_1fde98abea2f9b392522fd48016b24e4 -oout
cd out
file for150.exe
for150.exe: PE32 executable for MS Windows (console) Intel 80386 32-bit
```

**Expected:** we see that the exe contains several .

### analysis: Write-up (command 2)

by polym This writeup is based on a writeup by Tin . Note: This writeup is work in progress and not really finished :/ We are given a zip archive that contains a PE executable: Using an online Windows exectuable sandbox such as malwr or reverse.it/hybrid-analysis.com, we see that the exe contains several .pyd files, which are just executables made from python code TODO: Extract pyd files from exe -- help if you know how to do this :) After extracting the pyd files, we can decompile them, e.g. us

```bash
+bash-4.3$ curl http://{target_ip}/g3tfla9_for100.php -A "Whitehat.vn" && echo
<REDACTED_FLAG>
```

**Expected:** we see that the exe contains several .

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `whitehat-grand-prix-qualification-2015/forensics/sa-pa/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/whitehat-grand-prix-qualification-2015/forensics/sa-pa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
