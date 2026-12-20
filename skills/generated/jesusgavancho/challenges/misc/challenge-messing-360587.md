---
id: challenge-messing-360587
name: messing
description: Apk is a zip file (kinda) Java / Dalvik bytecode Cannot be run by processor. Can be run by VM (JVM/DVM). DVM: code that your processor can run, takes Dalvik bytecode as input and executes intended behaviour. We use virtual machine so that the same code can run across multiple devices / architectures (DVM is custom). There is on security benefit to having a virtual machine. Dalvik bytecode verifier Checks if the bytecode is well-formed. Dalvik is easy to disassemble. Therefore bad for the bad guys. What can bad guys do then? You can still obfuscate (Reflection). You can also load code dynamical
category: misc
triggers: [messing, general, unknown]
tools: [strings, file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-ff2284b6ebe8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# messing

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-ff2284b6ebe8.json` (`TECH-42DBC4F665F22A7A`)
**Source validation:** `imported`

## When to use

- messing
- general
- Unknown

## Steps

### 1. 7 - Messing with Android apps

Apk is a zip file (kinda) Java / Dalvik bytecode Cannot be run by processor. Can be run by VM (JVM/DVM). DVM: code that your processor can run, takes Dalvik bytecode as input and executes intended behaviour. We use virtual machine so that the same code can run across multiple devices / architectures (DVM is custom). There is on security benefit to having a virtual machine. Dalvik bytecode verifier Checks if the bytecode is well-formed. Dalvik is easy to disassemble. Therefore bad for the bad guy

```bash
unzip app.apk
```

### 2. 7 - Messing with Android apps (command 2)

Apk is a zip file (kinda) Java / Dalvik bytecode Cannot be run by processor. Can be run by VM (JVM/DVM). DVM: code that your processor can run, takes Dalvik bytecode as input and executes intended behaviour. We use virtual machine so that the same code can run across multiple devices / architectures (DVM is custom). There is on security benefit to having a virtual machine. Dalvik bytecode verifier Checks if the bytecode is well-formed. Dalvik is easy to disassemble. Therefore bad for the bad guy

```bash
int pig(int x) {
    return 2*x;
}
```

### 3. 7 - Messing with Android apps (command 3)

Apk is a zip file (kinda) Java / Dalvik bytecode Cannot be run by processor. Can be run by VM (JVM/DVM). DVM: code that your processor can run, takes Dalvik bytecode as input and executes intended behaviour. We use virtual machine so that the same code can run across multiple devices / architectures (DVM is custom). There is on security benefit to having a virtual machine. Dalvik bytecode verifier Checks if the bytecode is well-formed. Dalvik is easy to disassemble. Therefore bad for the bad guy Documented artifact: .method pig(I)I .registers 3 mul-int/lit8 v0, v2, 0x2 return v0 .end method

### 4. adb

interact with apps and devices/emulators Documented artifact: $ adb devices $ adb install app.apk $ adb uninstall com.mobisec.testapp # package name $ adb logcat $ adb push file.txt /sdcard/file.txt # push to device $ adb pull /sdcard/file.txt file.txt # pull from device $ adb shell # get a shell on the device $ adb shell ls # execute "ls" on the device $ adb shell am start -n / $ adb shell pm grant $ adb shell dumpsys

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
