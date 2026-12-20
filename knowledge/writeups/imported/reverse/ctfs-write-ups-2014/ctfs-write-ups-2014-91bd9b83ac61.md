# Sharif University Quals CTF 2014: Commercial Application

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EEB53F47A3B37946`
> Repository: ctfs/write-ups-2014
> Original path: su-ctf-quals-2014/commercial_application/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/commercial_application/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Su CTF Quals 2014
**Difficulty:** 

## Description

We are given an Android application file suCTF.apk and have to look for a serial number, according to the description. Let's first run it, using an Android Virtual Device and the adb tool: We can click on various elements named Picture-0, Picture-1 and Picture-2 and see an alert box (Toast) when clicking on the latter two elements: If we click on the settings button, we have to insert a Product Key, which might be the serial number the description is talking about. So let's reverse suCTF.apk, e.g. with an advanced decompiler like jadx for a good dex to java conversion as well as apktool to get everything else, e.g. the resources and the manifest AndroidManifest.xml. In the manifest, we can s

## Concept

We are given an Android application file suCTF.apk and have to look for a serial number, according to the description. Let's first run it, using an Android Virtual Device and the adb tool: We can click on various elements named Picture-0, Picture-1 and Picture-2 and see an alert box (Toast) when clicking on the latter two elements: If we click on the settings button, we have to insert a Product Key, which might be the serial number the description is talking about. So let's reverse suCTF.apk, e.g. with an advanced decompiler like jadx for a good dex to java conversion as well as apktool to get everything else, e.g. the resources and the manifest AndroidManifest.xml. In the manifest, we can s

## Objective

Reproduce the documented solution for Sharif University Quals CTF 2014: Commercial Application and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file, jadx

## Phases

### analysis: Write-up

We are given an Android application file suCTF.apk and have to look for a serial number, according to the description. Let's first run it, using an Android Virtual Device and the adb tool: We can click on various elements named Picture-0, Picture-1 and Picture-2 and see an alert box (Toast) when clicking on the latter two elements: If we click on the settings button, we have to insert a Product Key, which might be the serial number the description is talking about. So let's reverse suCTF.apk, e.

```bash
android avd &
abd install suCTF.apk
5139 KB/s (1653085 bytes in 0.314s)
	pkg: /data/local/tmp/suCTF.apk
Success
```

**Expected:** DB_PATH = "/data/data/edu.sharif.ctf/databases/";
DB_NAME = "db.db";
TABLE_NAME = "config";
SELECT_QUERY = "SELECT  * FROM " + TABLE_NAME + " WHERE a=1";
[...]
AppConfig agency = new AppConfig();
Cursor cursor = this.myDataBase.rawQuery(SELECT_QUERY, null);¶
[...]
agency.setSecurityIv(cursor.getString(IcsLinearLayout.SHOW_DIVIDER_END));
gency.setSecurityKey(cursor.getString(FragmentManagerImpl.ANIM_STYLE_FADE_ENTER));

### analysis: Write-up (command 2)

We are given an Android application file suCTF.apk and have to look for a serial number, according to the description. Let's first run it, using an Android Virtual Device and the adb tool: We can click on various elements named Picture-0, Picture-1 and Picture-2 and see an alert box (Toast) when clicking on the latter two elements: If we click on the settings button, we have to insert a Product Key, which might be the serial number the description is talking about. So let's reverse suCTF.apk, e.

```bash
sqlite3 -cmd '.headers ON' db.db <<< '.tables'
config
sqlite3 -cmd '.headers ON' db.db <<< 'select * from config;'
a|b|c|d|e|f|g|h|i
1|2|2014|0|a5efdbd57b84ca36|37eaae0141f1a3adf8a1dee655853714|1000|ctf.sharif.edu|9
```

**Expected:** DB_PATH = "/data/data/edu.sharif.ctf/databases/";
DB_NAME = "db.db";
TABLE_NAME = "config";
SELECT_QUERY = "SELECT  * FROM " + TABLE_NAME + " WHERE a=1";
[...]
AppConfig agency = new AppConfig();
Cursor cursor = this.myDataBase.rawQuery(SELECT_QUERY, null);¶
[...]
agency.setSecurityIv(cursor.getString(IcsLinearLayout.SHOW_DIVIDER_END));
gency.setSecurityKey(cursor.getString(FragmentManagerImpl.ANIM_STYLE_FADE_ENTER));

### analysis: Write-up (command 3)

We are given an Android application file suCTF.apk and have to look for a serial number, according to the description. Let's first run it, using an Android Virtual Device and the adb tool: We can click on various elements named Picture-0, Picture-1 and Picture-2 and see an alert box (Toast) when clicking on the latter two elements: If we click on the settings button, we have to insert a Product Key, which might be the serial number the description is talking about. So let's reverse suCTF.apk, e.

```bash
javac keym.java && java keym | xxd -r -p && echo
fl-ag-IS-se-ri-al-NU-MB-ER
```

**Expected:** DB_PATH = "/data/data/edu.sharif.ctf/databases/";
DB_NAME = "db.db";
TABLE_NAME = "config";
SELECT_QUERY = "SELECT  * FROM " + TABLE_NAME + " WHERE a=1";
[...]
AppConfig agency = new AppConfig();
Cursor cursor = this.myDataBase.rawQuery(SELECT_QUERY, null);¶
[...]
agency.setSecurityIv(cursor.getString(IcsLinearLayout.SHOW_DIVIDER_END));
gency.setSecurityKey(cursor.getString(FragmentManagerImpl.ANIM_STYLE_FADE_ENTER));

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `su-ctf-quals-2014/commercial_application/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/commercial_application/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
