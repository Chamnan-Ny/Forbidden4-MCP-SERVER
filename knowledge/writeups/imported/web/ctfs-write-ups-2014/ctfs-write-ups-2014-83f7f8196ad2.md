# DEFKTHON CTF: Web 300

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CCE056960FFB9CB8`
> Repository: ctfs/write-ups-2014
> Original path: defkthon-ctf/web-300/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/web-300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Defkthon CTF
**Difficulty:** 

## Description

We’re given an Android application package file, web300.apk. *.apk files are essentially zip files with a different extension. If you rename it to web300.apk.zip and extract it, you’ll see it contains a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Now, \*.jar files are essentially zip files too. We can just rename web300-dex2jar.jar to web300-dex2jar.jar.zip and unzip it to unpack its contents. Alternatively, this command has the same result: In this case, the resulting source files

## Concept

We’re given an Android application package file, web300.apk. *.apk files are essentially zip files with a different extension. If you rename it to web300.apk.zip and extract it, you’ll see it contains a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Now, \*.jar files are essentially zip files too. We can just rename web300-dex2jar.jar to web300-dex2jar.jar.zip and unzip it to unpack its contents. Alternatively, this command has the same result: In this case, the resulting source files

## Objective

Reproduce the documented solution for DEFKTHON CTF: Web 300 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl, file

## Phases

### analysis: Write-up

We’re given an Android application package file, web300.apk. *.apk files are essentially zip files with a different extension. If you rename it to web300.apk.zip and extract it, you’ll see it contains a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Now, \*.jar files are essentially zip f

```bash
d2j-dex2jar web300.apk
dex2jar web300.apk -> web300-dex2jar.jar
```

**Expected:** We love android !!

### analysis: Write-up (command 2)

We’re given an Android application package file, web300.apk. *.apk files are essentially zip files with a different extension. If you rename it to web300.apk.zip and extract it, you’ll see it contains a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Now, \*.jar files are essentially zip f

```bash
jar xf web300-dex2jar.jar
```

**Expected:** We love android !!

### analysis: Write-up (command 3)

We’re given an Android application package file, web300.apk. *.apk files are essentially zip files with a different extension. If you rename it to web300.apk.zip and extract it, you’ll see it contains a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Now, \*.jar files are essentially zip f

```java
private Runnable Check = new Runnable()
{
  public void run()
  {
    TelephonyManager localTelephonyManager = (TelephonyManager)MainActivity.this.getSystemService("phone");
    String str1 = localTelephonyManager.getDeviceId();
    String str2 = localTelephonyManager.getSimSerialNumber();
    int i = new Random().nextInt(300);
    ((WebView)MainActivity.this.findViewById(2131230723)).postUrl("http://challenges.defconkerala.com/web/300/update.php", EncodingUtils.getBytes("pwd=" + Integer.toString(i) + "&imei=" + str1 + "&div=" + str2, "BASE64"));
  }
};
private EditText paswd;
```

**Expected:** We love android !!

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `defkthon-ctf/web-300/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/web-300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
