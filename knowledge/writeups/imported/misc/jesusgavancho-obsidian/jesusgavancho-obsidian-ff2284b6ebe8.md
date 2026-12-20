# messing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-42DBC4F665F22A7A`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/mobisec/slides/messing.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/messing.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Apk is a zip file (kinda) Java / Dalvik bytecode Cannot be run by processor. Can be run by VM (JVM/DVM). DVM: code that your processor can run, takes Dalvik bytecode as input and executes intended behaviour. We use virtual machine so that the same code can run across multiple devices / architectures (DVM is custom). There is on security benefit to having a virtual machine. Dalvik bytecode verifier Checks if the bytecode is well-formed. Dalvik is easy to disassemble. Therefore bad for the bad guys. What can bad guys do then? You can still obfuscate (Reflection). You can also load code dynamically. Or use native code (no such thing as native code verifier, Google NaCl doesn't apply). Dalvik by

## Concept

Apk is a zip file (kinda) Java / Dalvik bytecode Cannot be run by processor. Can be run by VM (JVM/DVM). DVM: code that your processor can run, takes Dalvik bytecode as input and executes intended behaviour. We use virtual machine so that the same code can run across multiple devices / architectures (DVM is custom). There is on security benefit to having a virtual machine. Dalvik bytecode verifier Checks if the bytecode is well-formed. Dalvik is easy to disassemble. Therefore bad for the bad guys. What can bad guys do then? You can still obfuscate (Reflection). You can also load code dynamically. Or use native code (no such thing as native code verifier, Google NaCl doesn't apply). Dalvik by

## Objective

Reproduce the documented solution for messing and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 7 - Messing with Android apps
- 7 - Messing with Android apps (command 2)
- 7 - Messing with Android apps (command 3)
- adb

## Tools

strings, file

## Phases

### analysis: 7 - Messing with Android apps

Apk is a zip file (kinda) Java / Dalvik bytecode Cannot be run by processor. Can be run by VM (JVM/DVM). DVM: code that your processor can run, takes Dalvik bytecode as input and executes intended behaviour. We use virtual machine so that the same code can run across multiple devices / architectures (DVM is custom). There is on security benefit to having a virtual machine. Dalvik bytecode verifier Checks if the bytecode is well-formed. Dalvik is easy to disassemble. Therefore bad for the bad guy

```bash
unzip app.apk
```

### analysis: 7 - Messing with Android apps (command 2)

Apk is a zip file (kinda) Java / Dalvik bytecode Cannot be run by processor. Can be run by VM (JVM/DVM). DVM: code that your processor can run, takes Dalvik bytecode as input and executes intended behaviour. We use virtual machine so that the same code can run across multiple devices / architectures (DVM is custom). There is on security benefit to having a virtual machine. Dalvik bytecode verifier Checks if the bytecode is well-formed. Dalvik is easy to disassemble. Therefore bad for the bad guy

```java
int pig(int x) {
    return 2*x;
}
```

### analysis: 7 - Messing with Android apps (command 3)

Apk is a zip file (kinda) Java / Dalvik bytecode Cannot be run by processor. Can be run by VM (JVM/DVM). DVM: code that your processor can run, takes Dalvik bytecode as input and executes intended behaviour. We use virtual machine so that the same code can run across multiple devices / architectures (DVM is custom). There is on security benefit to having a virtual machine. Dalvik bytecode verifier Checks if the bytecode is well-formed. Dalvik is easy to disassemble. Therefore bad for the bad guy

Documented artifact:
.method pig(I)I
    .registers 3

    mul-int/lit8 v0, v2, 0x2

    return v0
.end method

### analysis: adb

interact with apps and devices/emulators

Documented artifact:
$ adb devices

$ adb install app.apk
$ adb uninstall com.mobisec.testapp # package name

$ adb logcat

$ adb push file.txt /sdcard/file.txt # push to device
$ adb pull /sdcard/file.txt file.txt # pull from device

$ adb shell # get a shell on the device
$ adb shell ls # execute "ls" on the device

$ adb shell am start -n /
$ adb shell pm grant  
$ adb shell dumpsys

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/mobisec/slides/messing.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/messing.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
