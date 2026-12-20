# macOS Apple Scripts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5AD79AC7D16511B2`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-tcc/macos-tcc-bypasses/macos-apple-scripts.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-tcc/macos-tcc-bypasses/macos-apple-scripts.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

It's a scripting language used for task automation interacting with remote processes. It makes pretty easy to ask other processes to perform some actions. Malware may abuse these features to abuse functions exported by other processes.\ For example, a malware could inject arbitrary JS code in browser opened pages. Or auto click some allow permissions requested to the user; Here you have some examples: https://github.com/abbeycode/AppleScripts\ Find more info about malware using applescripts here. Apple scripts may be easily "compiled". These versions can be easily "decompiled" with osadecompile However, this scripts can also be exported as "Read only" (via the "Export..." option): and tin th

## Concept

It's a scripting language used for task automation interacting with remote processes. It makes pretty easy to ask other processes to perform some actions. Malware may abuse these features to abuse functions exported by other processes.\ For example, a malware could inject arbitrary JS code in browser opened pages. Or auto click some allow permissions requested to the user; Here you have some examples: https://github.com/abbeycode/AppleScripts\ Find more info about malware using applescripts here. Apple scripts may be easily "compiled". These versions can be easily "decompiled" with osadecompile However, this scripts can also be exported as "Read only" (via the "Export..." option): and tin th

## Objective

Reproduce the documented solution for macOS Apple Scripts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Apple Scripts
- Apple Scripts (command 2)

## Tools

file

## Phases

### analysis: Apple Scripts

It's a scripting language used for task automation interacting with remote processes. It makes pretty easy to ask other processes to perform some actions. Malware may abuse these features to abuse functions exported by other processes.\ For example, a malware could inject arbitrary JS code in browser opened pages. Or auto click some allow permissions requested to the user; Here you have some examples: https://github.com/abbeycode/AppleScripts\ Find more info about malware using applescripts here

Documented artifact:
tell window 1 of process "SecurityAgent"
     click button "Always Allow" of group 1
end tell

### analysis: Apple Scripts (command 2)

It's a scripting language used for task automation interacting with remote processes. It makes pretty easy to ask other processes to perform some actions. Malware may abuse these features to abuse functions exported by other processes.\ For example, a malware could inject arbitrary JS code in browser opened pages. Or auto click some allow permissions requested to the user; Here you have some examples: https://github.com/abbeycode/AppleScripts\ Find more info about malware using applescripts here

```bash
file mal.scpt
mal.scpt: AppleScript compiled
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-tcc/macos-tcc-bypasses/macos-apple-scripts.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-tcc/macos-tcc-bypasses/macos-apple-scripts.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
