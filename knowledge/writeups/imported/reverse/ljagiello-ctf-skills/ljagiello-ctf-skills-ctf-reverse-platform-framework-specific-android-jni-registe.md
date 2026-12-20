# CTF Reverse - Platform & Framework-Specific Techniques - Android JNI RegisterNatives Obfuscation (HTB WonderSMS)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-543B739C88D5B73F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-platforms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#android-jni-registernatives-obfuscation-htb-wondersms
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Android app loads native library with System.loadLibrary(), but uses RegisterNatives in JNI_OnLoad instead of standard JNI naming convention (Java_com_pkg_Class_method). This hides which C++ function handles each Java native method.

## Concept

Apply the documented Android JNI RegisterNatives Obfuscation (HTB WonderSMS) technique when a challenge shows the same pattern.

## Objective

Apply the documented Android JNI RegisterNatives Obfuscation (HTB WonderSMS) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Android app loads native library with System.loadLibrary(), but uses RegisterNatives in JNI_OnLoad instead of standard JNI naming convention (Java_com_pkg_Class_method). This hides
- Android JNI RegisterNatives Obfuscation (HTB WonderSMS)

## Tools

ghidra, jadx

## Phases

### analysis: Recognize Android JNI RegisterNatives Obfuscation (HTB WonderSMS)

Android app loads native library with System.loadLibrary(), but uses RegisterNatives in JNI_OnLoad instead of standard JNI naming convention (Java_com_pkg_Class_method). This hides which C++ function handles each Java native method.

### exploitation: Android JNI RegisterNatives Obfuscation (HTB WonderSMS)

Apply the documented android jni registernatives obfuscation (htb wondersms) technique with challenge-specific parameters and inspect the result.

```java
// In decompiled Java (jadx):
static { System.loadLibrary("audio"); }
private final native ProcessedMessage processMessage(SmsMessage msg);
```

### analysis: Android JNI RegisterNatives Obfuscation (HTB WonderSMS) (implementation 2)

Apply the documented android jni registernatives obfuscation (htb wondersms) technique with challenge-specific parameters and inspect the result.

**Expected:** // JNI_OnLoad registers functions manually:
static JNINativeMethod methods[] = {
    {"processMessage", "(Landroid/telephony/SmsMessage;)LProcessedMessage;", (void*)real_handler}
};
(*env)->RegisterNatives(env, clazz, methods, 1);

### analysis: Android JNI RegisterNatives Obfuscation (HTB WonderSMS) (implementation 3)

Apply the documented android jni registernatives obfuscation (htb wondersms) technique with challenge-specific parameters and inspect the result.

```bash
# x86_64 gives best Ghidra decompilation (most similar to desktop code)
# Extract from APK:
unzip WonderSMS.apk -d extracted/
ls extracted/lib/x86_64/  # Prefer this over arm64-v8a for static analysis
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-platforms.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#android-jni-registernatives-obfuscation-htb-wondersms

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
