# trends notification - Misc, 250 points (46 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D68054B7F156FD0`
> Repository: pwning/public-writeup
> Original path: codegate2024/misc_trends_notification/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2024/misc_trends_notification/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Codegate 2024
**Difficulty:** 

## Description

Upon decompiling the apk, with apktool, we notice in AndroidManifest.xml that the app loads on to com.ctf.trendsnotification.MainActivity as the only activity. While looking for suspicious code, we notice a mention of flag in src/z1/c.java. We identify the following pieces of relevant code: By patching the smali file for the app, and printing out the xor key in map.get("key") in the activity, we see that the xor key is lol. xorkey.webp Since the encrypted flag and the operations required to encrypt the flag are available statically, we write the following decryption routine. The solve script is implemented in solve.py. Using this, we get our flag codegate2024{<REDACTED_HASH>

## Concept

Upon decompiling the apk, with apktool, we notice in AndroidManifest.xml that the app loads on to com.ctf.trendsnotification.MainActivity as the only activity. While looking for suspicious code, we notice a mention of flag in src/z1/c.java. We identify the following pieces of relevant code: By patching the smali file for the app, and printing out the xor key in map.get("key") in the activity, we see that the xor key is lol. xorkey.webp Since the encrypted flag and the operations required to encrypt the flag are available statically, we write the following decryption routine. The solve script is implemented in solve.py. Using this, we get our flag codegate2024{<REDACTED_HASH>

## Objective

Reproduce the documented solution for trends notification - Misc, 250 points (46 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Decompiling the Android app
- Decompiling the Android app (command 2)
- Decompiling the Android app (command 3)

## Tools

python, file

## Phases

### analysis: Decompiling the Android app

Upon decompiling the apk, with apktool, we notice in AndroidManifest.xml that the app loads on to com.ctf.trendsnotification.MainActivity as the only activity. While looking for suspicious code, we notice a mention of flag in src/z1/c.java. We identify the following pieces of relevant code: By patching the smali file for the app, and printing out the xor key in map.get("key") in the activity, we see that the xor key is lol. xorkey.webp Since the encrypted flag and the operations required to encr

```java
public static final boolean encrypt_data_check(String s)
    {
        r4.h.d(s, "encrypt_data");
        return s == "0f010a0c0c121e1166656763236c68636c69676a6e6a20247524797679717675752b7b7b787b7b7c327d7fc288c2863e";
    }
```

**Expected:** we see that the xor key is lol.

### analysis: Decompiling the Android app (command 2)

Upon decompiling the apk, with apktool, we notice in AndroidManifest.xml that the app loads on to com.ctf.trendsnotification.MainActivity as the only activity. While looking for suspicious code, we notice a mention of flag in src/z1/c.java. We identify the following pieces of relevant code: By patching the smali file for the app, and printing out the xor key in map.get("key") in the activity, we see that the xor key is lol. xorkey.webp Since the encrypted flag and the operations required to encr

```java
c.encrypt("flag", ((String) (obj7)));
```

**Expected:** we see that the xor key is lol.

### analysis: Decompiling the Android app (command 3)

Upon decompiling the apk, with apktool, we notice in AndroidManifest.xml that the app loads on to com.ctf.trendsnotification.MainActivity as the only activity. While looking for suspicious code, we notice a mention of flag in src/z1/c.java. We identify the following pieces of relevant code: By patching the smali file for the app, and printing out the xor key in map.get("key") in the activity, we see that the xor key is lol. xorkey.webp Since the encrypted flag and the operations required to encr

```java
public static final String encrypt(String s, String s1)
    {
    ...
    s = customOperation(xorOperation(s, s1));
```

**Expected:** we see that the xor key is lol.

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2024/misc_trends_notification/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2024/misc_trends_notification/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
