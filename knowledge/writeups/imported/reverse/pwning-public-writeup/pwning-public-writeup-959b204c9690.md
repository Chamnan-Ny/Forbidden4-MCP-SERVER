# Welcome to droid

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDF678625050CDBB`
> Repository: pwning/public-writeup
> Original path: codegate2018/Welcome to droid/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/Welcome%20to%20droid/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Codegate 2018
**Difficulty:** 

## Description

We are given an APK file, droid.apk, which we analyze using jadx. It contains four classes: MainActivity Main2Activity Main3Activity Main4Activity From the decompiled source code, it was obvious that none of the classes were interesting, except Main4Activity which calls into a JNI function, *stringFromJNI*. At this point we extracted the JNI libraries and immediately noticed that there were a large number of included architectures: arm64, arm, armv7, mips, mips64, x86, and x86\_64. This made us consider that there might be differences between the different architectures. By comparing the exports, we could quickly see that the x86 library had an additional JNI function, whose name matches with the activity that calls the JNI function. Trying to view Java_com_example_puing_a2018codegate_Main4Activity_stringFromJNI in IDA was a mistake, because it was very obfuscated. However, we notice tha

## Concept

We are given an APK file, droid.apk, which we analyze using jadx. It contains four classes: MainActivity Main2Activity Main3Activity Main4Activity From the decompiled source code, it was obvious that none of the classes were interesting, except Main4Activity which calls into a JNI function, *stringFromJNI*. At this point we extracted the JNI libraries and immediately noticed that there were a large number of included architectures: arm64, arm, armv7, mips, mips64, x86, and x86\_64. This made us consider that there might be differences between the different architectures. By comparing the exports, we could quickly see that the x86 library had an additional JNI function, whose name matches with the activity that calls the JNI function. Trying to view Java_com_example_puing_a2018codegate_Main4Activity_stringFromJNI in IDA was a mistake, because it was very obfuscated. However, we notice tha

## Objective

Reproduce the documented solution for Welcome to droid and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Welcome to droid - Reversing Challenge
- Welcome to droid - Reversing Challenge (command 2)
- Welcome to droid - Reversing Challenge (command 3)

## Tools

gdb, file, jadx

## Phases

### analysis: Welcome to droid - Reversing Challenge

We are given an APK file, droid.apk, which we analyze using jadx. It contains four classes: MainActivity Main2Activity Main3Activity Main4Activity From the decompiled source code, it was obvious that none of the classes were interesting, except Main4Activity which calls into a JNI function, *stringFromJNI*. At this point we extracted the JNI libraries and immediately noticed that there were a large number of included architectures: arm64, arm, armv7, mips, mips64, x86, and x86\_64. This made us

Documented artifact:
lib/mips/libnative-lib.so
00004150 T Java_com_example_puing_a2018codegate_MainActivity_stringFromJNI

lib/mips64/libnative-lib.so
0000000000009490 T Java_com_example_puing_a2018codegate_MainActivity_stringFromJNI

lib/x86/libnative-lib.so
000043d0 T Java_com_example_puing_a2018codegate_Main4Activity_stringFromJNI
000042b0 T Java_com_example_puing_a2018codegate_MainActivity_stringFromJNI

lib/x86_64/libnative-lib.so
0000000000007090 T Java_com_example_puing_a2018codegate_MainActivity_stringFromJNI

### analysis: Welcome to droid - Reversing Challenge (command 2)

We are given an APK file, droid.apk, which we analyze using jadx. It contains four classes: MainActivity Main2Activity Main3Activity Main4Activity From the decompiled source code, it was obvious that none of the classes were interesting, except Main4Activity which calls into a JNI function, *stringFromJNI*. At this point we extracted the JNI libraries and immediately noticed that there were a large number of included architectures: arm64, arm, armv7, mips, mips64, x86, and x86\_64. This made us

Documented artifact:
int main()
{
    void *module = dlopen("./libnative-lib.so", 1);
    void (*f)(int) = dlsym(module, "Java_com_example_puing_a2018codegate_Main4Activity_stringFromJNI");
    f(0);
    return 0;
}

### analysis: Welcome to droid - Reversing Challenge (command 3)

We are given an APK file, droid.apk, which we analyze using jadx. It contains four classes: MainActivity Main2Activity Main3Activity Main4Activity From the decompiled source code, it was obvious that none of the classes were interesting, except Main4Activity which calls into a JNI function, *stringFromJNI*. At this point we extracted the JNI libraries and immediately noticed that there were a large number of included architectures: arm64, arm, armv7, mips, mips64, x86, and x86\_64. This made us

Documented artifact:
(gdb) x/s $ecx
0xb7b720cc: "Wol!! awesome!! <REDACTED_FLAG> hahahah!!"

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2018/Welcome to droid/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/Welcome%20to%20droid/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
