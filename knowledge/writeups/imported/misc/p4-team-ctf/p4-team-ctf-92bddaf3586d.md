# re 100 android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CC64E68F33925EB`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/re_100_android/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/re_100_android/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

Find the Flag!! Download ENG PL We download android application given to us by challenge creators. First think we do is packing it into java decompiler (http://www.javadecompilers.com/apk). Most of code is boring and uninteresting, but one of functions is clearly more interesting: As you can see, this function gets text from button and uses "IsCorrect" method to check input validity. If input is valid, flag is given to the user. Fortunately, IsCorrect is native function, so we have to disassemble ARM library to get our hands on the flag. libadnjni.so Function IsCorrect is very long, but most of it is not important. In fact, everything it does is calling strcmp on constant input. To be precis

## Concept

Find the Flag!! Download ENG PL We download android application given to us by challenge creators. First think we do is packing it into java decompiler (http://www.javadecompilers.com/apk). Most of code is boring and uninteresting, but one of functions is clearly more interesting: As you can see, this function gets text from button and uses "IsCorrect" method to check input validity. If input is valid, flag is given to the user. Fortunately, IsCorrect is native function, so we have to disassemble ARM library to get our hands on the flag. libadnjni.so Function IsCorrect is very long, but most of it is not important. In fact, everything it does is calling strcmp on constant input. To be precis

## Objective

Reproduce the documented solution for re 100 android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Android (Reverse, 100p)
- Android (Reverse, 100p) (command 2)

## Phases

### analysis: Android (Reverse, 100p)

Find the Flag!! Download ENG PL We download android application given to us by challenge creators. First think we do is packing it into java decompiler (http://www.javadecompilers.com/apk). Most of code is boring and uninteresting, but one of functions is clearly more interesting: As you can see, this function gets text from button and uses "IsCorrect" method to check input validity. If input is valid, flag is given to the user. Fortunately, IsCorrect is native function, so we have to disassembl

```java
public void onClick(View view) {
    String str = new String(" ");
    str = this.f5a.f1b.getText().toString();
    Log.v("EditText", this.f5a.f1b.getText().toString());
    String str2 = new String("");
    int processObjectArrayFromNative = this.f5a.processObjectArrayFromNative(str);
    int IsCorrect = this.f5a.IsCorrect(str);
    str = new StringBuilder(String.valueOf(this.f5a.f3d + processObjectArrayFromNative)).append(" ").toString();
    try {
        MessageDigest instance = MessageDigest.getInstance("MD5");
        instance.update(str.getBytes());
        byte[] digest = instance.digest();
        StringBuffer stringBuffer = new StringBuffer();
        for (byte b : digest) {
            stringBuffer.append(Integer.toString((b & 255) + 256, 16).substring(1));
        }
        if (IsCorrect == 1 && this.f5a.f4e != "unknown") {
            this.f5a.f2c.setText("Sharif_CTF(" + stringBuffer.toString() + ")");
        }
        if (IsCorrect == 1 && this.f5a.f4e == "unknown") {
            this.f5a.f2c.setText("Just keep Trying :-)");
        }
        if (IsCorrect == 0) {
            this.f5a.f2c.setText("Just keep Trying :-)");
        }
    } catch (NoSuchAlgorithmException e) {
        e.printStackTrace();
    }
}
```

### analysis: Android (Reverse, 100p) (command 2)

Find the Flag!! Download ENG PL We download android application given to us by challenge creators. First think we do is packing it into java decompiler (http://www.javadecompilers.com/apk). Most of code is boring and uninteresting, but one of functions is clearly more interesting: As you can see, this function gets text from button and uses "IsCorrect" method to check input validity. If input is valid, flag is given to the user. Fortunately, IsCorrect is native function, so we have to disassembl

```java
public void onClick(View view) {
    String str = new String(" ");
    str = this.f5a.f1b.getText().toString();
    Log.v("EditText", this.f5a.f1b.getText().toString());
    String str2 = new String("");
    int processObjectArrayFromNative = this.f5a.processObjectArrayFromNative(str);
    int IsCorrect = this.f5a.IsCorrect(str);
    str = new StringBuilder(String.valueOf(this.f5a.f3d + processObjectArrayFromNative)).append(" ").toString();
    try {
        MessageDigest instance = MessageDigest.getInstance("MD5");
        instance.update(str.getBytes());
        byte[] digest = instance.digest();
        StringBuffer stringBuffer = new StringBuffer();
        for (byte b : digest) {
            stringBuffer.append(Integer.toString((b & 255) + 256, 16).substring(1));
        }
        if (IsCorrect == 1 && this.f5a.f4e != "unknown") {
            this.f5a.f2c.setText("Sharif_CTF(" + stringBuffer.toString() + ")");
        }
        if (IsCorrect == 1 && this.f5a.f4e == "unknown") {
            this.f5a.f2c.setText("Just keep Trying :-)");
        }
        if (IsCorrect == 0) {
            this.f5a.f2c.setText("Just keep Trying :-)");
        }
    } catch (NoSuchAlgorithmException e) {
        e.printStackTrace();
    }
}
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/re_100_android/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/re_100_android/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
