# Not Found

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5C26FF6B661EC34`
> Repository: ctfs/write-ups-2014
> Original path: qiwi-ctf-2014/stolen-prototype/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/qiwi-ctf-2014/stolen-prototype/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Qiwi CTF 2014
**Difficulty:** 

## Description

The provided android100.apk file is an Android application package file. *.apk files are essentially ZIP files with a different extension. Extracting it reveals (among other things) a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Fun fact: *.jar files are essentially ZIP files too. We can just rename numdroid-dex2jar.jar to numdroid-dex2jar.jar.zip and unzip it to unpack its contents. Alternatively, this command has the same result: In this case, the resulting source files aren’t eas

## Concept

The provided android100.apk file is an Android application package file. *.apk files are essentially ZIP files with a different extension. Extracting it reveals (among other things) a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Fun fact: *.jar files are essentially ZIP files too. We can just rename numdroid-dex2jar.jar to numdroid-dex2jar.jar.zip and unzip it to unpack its contents. Alternatively, this command has the same result: In this case, the resulting source files aren’t eas

## Objective

Reproduce the documented solution for Not Found and recover the flag.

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

The provided android100.apk file is an Android application package file. *.apk files are essentially ZIP files with a different extension. Extracting it reveals (among other things) a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Fun fact: *.jar files are essentially ZIP files too. We ca

```bash
d2j-dex2jar android100.apk
dex2jar android100.apk -> android100-dex2jar.jar
```

**Expected:** reveals (among other things) a classes.

### analysis: Write-up (command 2)

The provided android100.apk file is an Android application package file. *.apk files are essentially ZIP files with a different extension. Extracting it reveals (among other things) a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Fun fact: *.jar files are essentially ZIP files too. We ca

```bash
jar xf android100-dex2jar.jar
```

**Expected:** reveals (among other things) a classes.

### analysis: Write-up (command 3)

The provided android100.apk file is an Android application package file. *.apk files are essentially ZIP files with a different extension. Extracting it reveals (among other things) a classes.dex file. *.dex files are compiled Android application code files, containing bytecode for the Dalvik Virtual Machine (the workhorse powering the Android system). Let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Fun fact: *.jar files are essentially ZIP files too. We ca

```java
private String a() {
 Character localCharacter = Character.valueOf('n'); // 'n'
 String str1 = this.d.substring(0, 1); // 'h'
 Log.d(getPackageName(), str1);
 // → D/com.mslc.ctf.piwiotp(15685): h
 StringBuilder localStringBuilder = new StringBuilder();
 DefaultHttpClient localDefaultHttpClient = new DefaultHttpClient();
 String str2 = str1 + "vty"; // 'hvty'
 Log.d(getPackageName(), localCharacter + "s" + str2 + "f" + localCharacter + "j" + str1);
 // → D/com.mslc.ctf.piwiotp(15685): nshvtyfnjh

 UsernamePasswordCredentials localUsernamePasswordCredentials = new UsernamePasswordCredentials("xxx", localCharacter + "s" + str2 + "f" + localCharacter + "j" + str1);
 // → username is `xxx` and password is `nshvtyfnjh`

 HttpGet localHttpGet = new HttpGet("https://qiwictf2014.ru:54321/account?key=" + "" + "&account=" + "afgssdfgsdgsfgdfbxcbsdbkjnkwej");
 try {
 localHttpGet.addHeader(BasicScheme.authenticate(localUsernamePasswordCredentials, "UTF-8", false));
 HttpResponse localHttpResponse = localDefaultHttpClient.execute(localHttpGet);
 if (localHttpResponse.getStatusLine().getStatusCode() == 200) {
 // …
 }
 } catch (…) {
 // …
 }
}
```

**Expected:** reveals (among other things) a classes.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `qiwi-ctf-2014/stolen-prototype/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/qiwi-ctf-2014/stolen-prototype/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
