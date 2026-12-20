# IceCTF 2015: Husavik

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C82011D7D1CB439`
> Repository: ctfs/write-ups-2015
> Original path: icectf-2015/forensics/husavik/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/forensics/husavik/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** IceCTF 2015
**Difficulty:** 

## Description

by polym We are given an Android Application, which we can decompile using a combination of apktool and jadx. After decompilation, we find several files inside the root directory: Having a look inside AndroidManifest.xml, we see that the MainActivity is tf.icec.husavik.MainActivity: So we cd into the tf/icec/husavik directory that contain several other decompiled .class Methods in .java source code: After looking at each source code file, we finally find a base64 encoded String in C0151b.java: Decoding this base64 encoded string reveals the flag, flag_wait_wasnt_it_dalvik:

## Concept

by polym We are given an Android Application, which we can decompile using a combination of apktool and jadx. After decompilation, we find several files inside the root directory: Having a look inside AndroidManifest.xml, we see that the MainActivity is tf.icec.husavik.MainActivity: So we cd into the tf/icec/husavik directory that contain several other decompiled .class Methods in .java source code: After looking at each source code file, we finally find a base64 encoded String in C0151b.java: Decoding this base64 encoded string reveals the flag, flag_wait_wasnt_it_dalvik:

## Objective

Reproduce the documented solution for IceCTF 2015: Husavik and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, jadx

## Phases

### analysis: Write-up

by polym We are given an Android Application, which we can decompile using a combination of apktool and jadx. After decompilation, we find several files inside the root directory: Having a look inside AndroidManifest.xml, we see that the MainActivity is tf.icec.husavik.MainActivity: So we cd into the tf/icec/husavik directory that contain several other decompiled .class Methods in .java source code: After looking at each source code file, we finally find a base64 encoded String in C0151b.java: D

```bash
+bash-4.3$ ls
AndroidManifest.xml     android                 husavik.jobf            log                     res                     tf
```

**Expected:** +bash-4.3$ cat C0151b.java
package tf.icec.husavik;
[...]
            objectOutputStream.writeObject("ZmxhZ193YWl0X3dhc250X2l0X2RhbHZpawo=");
[...]

### analysis: Write-up (command 2)

by polym We are given an Android Application, which we can decompile using a combination of apktool and jadx. After decompilation, we find several files inside the root directory: Having a look inside AndroidManifest.xml, we see that the MainActivity is tf.icec.husavik.MainActivity: So we cd into the tf/icec/husavik directory that contain several other decompiled .class Methods in .java source code: After looking at each source code file, we finally find a base64 encoded String in C0151b.java: D

```bash
cat AndroidManifest.xml
[...]
        
            
                
                
            
        
[...]
```

**Expected:** +bash-4.3$ cat C0151b.java
package tf.icec.husavik;
[...]
            objectOutputStream.writeObject("ZmxhZ193YWl0X3dhc250X2l0X2RhbHZpawo=");
[...]

### analysis: Write-up (command 3)

by polym We are given an Android Application, which we can decompile using a combination of apktool and jadx. After decompilation, we find several files inside the root directory: Having a look inside AndroidManifest.xml, we see that the MainActivity is tf.icec.husavik.MainActivity: So we cd into the tf/icec/husavik directory that contain several other decompiled .class Methods in .java source code: After looking at each source code file, we finally find a base64 encoded String in C0151b.java: D

```bash
+bash-4.3$ tree tf/
tf/
└── icec
    └── husavik
        ├── BuildConfig.java
        ├── C0150R.java
        ├── C0151b.java
        ├── C0152c.java
        ├── MainActivity.java
        └── RedHerring.java

2 directories, 6 files
```

**Expected:** +bash-4.3$ cat C0151b.java
package tf.icec.husavik;
[...]
            objectOutputStream.writeObject("ZmxhZ193YWl0X3dhc250X2l0X2RhbHZpawo=");
[...]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `icectf-2015/forensics/husavik/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/forensics/husavik/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
