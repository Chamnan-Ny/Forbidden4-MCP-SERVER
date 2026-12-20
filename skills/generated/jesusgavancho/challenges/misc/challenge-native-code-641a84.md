---
id: challenge-native-code-641a84
name: Native Code
description: Some components tend to be fast. CPU intensive components in C/C++. Google discourages its use.
category: misc
triggers: [native code, general, unknown, native, code]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-1f0a721fcce0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Native Code

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-1f0a721fcce0.json` (`TECH-FD0A6818DC3480D2`)
**Source validation:** `imported`

## When to use

- Native Code
- general
- Unknown

## Steps

### 1. Developing native code

java/com/mobisec/nativecodetest/MainActivity.java main/cpp/native-lib.cpp Documented artifact: public native String stringFromJNI(); static { System.loadLibrary("native-lib"); }

### 2. Developing native code (command 2)

java/com/mobisec/nativecodetest/MainActivity.java main/cpp/native-lib.cpp

```bash
#include 
#include 

extern "C"
JNIEXPORT jstring JNICALL
Java_com_mobisec_nativecodetest_MainActivity_stringFromJNI(
        JNIEnv* env,
        jobject /* this */) {
    std::string hello = "Hello from C++";
    return env->NewStringUTF(hello.c_str());
}
```

## Placeholders to review

`JNIEXPORT`, `JNICALL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
