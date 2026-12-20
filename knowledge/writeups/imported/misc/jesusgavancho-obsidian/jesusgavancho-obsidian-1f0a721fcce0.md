# Native Code

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD0A6818DC3480D2`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/mobisec/slides/native.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/native.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Some components tend to be fast. CPU intensive components in C/C++. Google discourages its use.

## Concept

Native code can interfere with the Dalvik code / memory. Native code can modify memory data structure (Java code invokes method A but instead it invokes method B). No barrier between Java and native code.

## Objective

Reproduce the documented solution for Native Code and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Developing native code
- Developing native code (command 2)

## Tools

file

## Phases

### analysis: Developing native code

java/com/mobisec/nativecodetest/MainActivity.java main/cpp/native-lib.cpp

Documented artifact:
public native String stringFromJNI();

static {
    System.loadLibrary("native-lib");
}

### analysis: Developing native code (command 2)

java/com/mobisec/nativecodetest/MainActivity.java main/cpp/native-lib.cpp

```text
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

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/mobisec/slides/native.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/native.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
