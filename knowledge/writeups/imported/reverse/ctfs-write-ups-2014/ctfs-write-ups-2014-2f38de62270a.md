# tinyCTF 2014: Ooooooh! What does this button do?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE1DA52D702AD910`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/ooooooh-what-does-this-button-do/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/ooooooh-what-does-this-button-do/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

Let’s unzip the provided rev200.zip file: The extracted rev200 file is another ZIP file: Well, actually, it might’ve been an Android application package file (*.apk). Anyway, let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Fun fact: *.jar files are essentially zip files too. We can just rename classes-dex2jar.jar to classes-dex2jar.jar.zip and unzip it to unpack its contents. Alternatively, this command has the same result: In this case, the resulting source files aren’t easily readable, so let’s use a decompiler. Open classes-dex2jar.jar in JD-GUI. Now we can view all the source code, or go to _File_ → _Save All Sources_ to save the sources so we can v

## Concept

Let’s unzip the provided rev200.zip file: The extracted rev200 file is another ZIP file: Well, actually, it might’ve been an Android application package file (*.apk). Anyway, let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Fun fact: *.jar files are essentially zip files too. We can just rename classes-dex2jar.jar to classes-dex2jar.jar.zip and unzip it to unpack its contents. Alternatively, this command has the same result: In this case, the resulting source files aren’t easily readable, so let’s use a decompiler. Open classes-dex2jar.jar in JD-GUI. Now we can view all the source code, or go to _File_ → _Save All Sources_ to save the sources so we can v

## Objective

Reproduce the documented solution for tinyCTF 2014: Ooooooh! What does this button do? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file

## Phases

### analysis: Write-up

Let’s unzip the provided rev200.zip file: The extracted rev200 file is another ZIP file: Well, actually, it might’ve been an Android application package file (*.apk). Anyway, let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Fun fact: *.jar files are essentially zip files too. We can just rename classes-dex2jar.jar to classes-dex2jar.jar.zip and unzip it to unpack its contents. Alternatively, this command has the same result: In this case, the resulting sourc

```bash
unzip rev200.zip
Archive:  rev200.zip
  inflating: rev200
```

### analysis: Write-up (command 2)

Let’s unzip the provided rev200.zip file: The extracted rev200 file is another ZIP file: Well, actually, it might’ve been an Android application package file (*.apk). Anyway, let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Fun fact: *.jar files are essentially zip files too. We can just rename classes-dex2jar.jar to classes-dex2jar.jar.zip and unzip it to unpack its contents. Alternatively, this command has the same result: In this case, the resulting sourc

```bash
unzip rev200
Archive:  rev200
  inflating: res/layout/activity_flag.xml
  inflating: res/layout/activity_main.xml
  inflating: res/menu/flag.xml
  inflating: res/menu/main.xml
  inflating: AndroidManifest.xml
  inflating: resources.arsc
  inflating: res/drawable-hdpi/ic_launcher.png
  inflating: res/drawable-mdpi/ic_launcher.png
  inflating: res/drawable-xhdpi/ic_launcher.png
  inflating: res/drawable-xxhdpi/ic_launcher.png
  inflating: classes.dex
  inflating: META-INF/MANIFEST.MF
  inflating: META-INF/CERT.SF
  inflating: META-INF/CERT.RSA
```

### analysis: Write-up (command 3)

Let’s unzip the provided rev200.zip file: The extracted rev200 file is another ZIP file: Well, actually, it might’ve been an Android application package file (*.apk). Anyway, let’s convert the bytecode in the classes.dex file back to a *.jar file using dex2jar: Fun fact: *.jar files are essentially zip files too. We can just rename classes-dex2jar.jar to classes-dex2jar.jar.zip and unzip it to unpack its contents. Alternatively, this command has the same result: In this case, the resulting sourc

```bash
d2j-dex2jar classes.dex
dex2jar classes.dex -> classes-dex2jar.jar
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/ooooooh-what-does-this-button-do/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/ooooooh-what-does-this-button-do/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
