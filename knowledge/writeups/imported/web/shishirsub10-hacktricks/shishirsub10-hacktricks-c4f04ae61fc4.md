# Android Applications Pentesting

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3A821DF37510B972`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/android-app-pentesting/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

An activity with the launchMode set to singleTask without any taskAffinity defined is vulnerable to task Hijacking. This means, that an application can be installed and if launched before the real application it could hijack the task of the real application (so the user will be interacting with the malicious application thinking he is using the real one). More info in: {% content-ref url="android-task-hijacking.md" %} android-task-hijacking.md {% endcontent-ref %}

## Concept

First of all, for analysing an APK you should take a look to the to the Java code using a decompiler.\ Please, read here to find information about different available decompilers.

## Objective

Reproduce the documented solution for Android Applications Pentesting and recover the flag.

## Prerequisites

- Install: pip3 install --user qark # --user is only needed if not using a virtualenv

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Other interesting tricks
- Other interesting tricks (command 2)
- Broken TLS
- Exploiting exported Activities

## Tools

burpsuite, python, strings, file, git, docker, frida

## Phases

### analysis: Other interesting tricks

Spoofing your location in Play Store Download APKs: https://apps.evozi.com/apk-downloader/, https://apkpure.com/es/, https://www.apkmirror.com/, https://apkcombo.com/es-es/apk-downloader/, https://github.com/kiber-io/apkd Extract APK from device: Merge all splits and base apks with APKEditor:

```bash
adb shell pm list packages
com.android.insecurebankv2

adb shell pm path com.android.insecurebankv2
package:/data/app/com.android.insecurebankv2-Jnf8pNgwy3QA_U5f-n_4jQ==/base.apk

adb pull /data/app/com.android.insecurebankv2-Jnf8pNgwy3QA_U5f-n_4jQ==/base.apk
```

### analysis: Other interesting tricks (command 2)

Spoofing your location in Play Store Download APKs: https://apps.evozi.com/apk-downloader/, https://apkpure.com/es/, https://www.apkmirror.com/, https://apkcombo.com/es-es/apk-downloader/, https://github.com/kiber-io/apkd Extract APK from device: Merge all splits and base apks with APKEditor:

```bash
mkdir splits
adb shell pm path com.android.insecurebankv2 | cut -d ':' -f 1 | xargs -n1 -i adb pull {} splits
java -jar ../APKEditor.jar m -i splits/ -o merged.apk

# after merging, you will need to align and sign the apk, personally, I like to use the uberapksigner
java -jar uber-apk-signer.jar -a merged.apk --allowResign -o merged_signed
```

### analysis: Broken TLS

Accept All Certificates For some reason sometimes developers accept all the certificates even if for example the hostname does not match with lines of code like the following one: A good way to test this is to try to capture the traffic using some proxy like Burp without authorising Burp CA inside the device. Also, you can generate with Burp a certificate for a different hostname and use it.

```java
SSLSocketFactory sf = new cc(trustStore);
sf.setHostnameVerifier(SSLSocketFactory.ALLOW_ALL_HOSTNAME_VERIFIER);
```

### exploitation: Exploiting exported Activities

Read this if you want to refresh what is an Android Activity.\ Also remember that the code of an activity starts in the onCreate method. Authorisation bypass When an Activity is exported you can invoke its screen from an external app. Therefore, if an activity with sensitive information is exported you could bypass the authentication mechanisms to access it. Learn how to exploit exported activities with Drozer. You can also start an exported activity from adb: PackageName is com.example.demo Exp

```bash
adb shell am start -n com.example.demo/com.example.test.MainActivity
```

**Expected:** return results.

### exploitation: **Exploiting Schemes / Deep links**

You can look for deep links manually, using tools like MobSF or scripts like this one.\ You can open a declared scheme using adb or a browser: {% code overflow="wrap" %} _Note that you can omit the package name and the mobile will automatically call the app that should open that link._ {% code overflow="wrap" %} Code executed In order to find the code that will be executed in the App, go to the activity called by the deeplink and search the function onNewIntent. Sensitive info Every time you fin

```bash
adb shell am start -a android.intent.action.VIEW -d "scheme://hostname/path?param=value" [your.package.name]
```

### exploitation: **Exploiting Schemes / Deep links** (command 2)

You can look for deep links manually, using tools like MobSF or scripts like this one.\ You can open a declared scheme using adb or a browser: {% code overflow="wrap" %} _Note that you can omit the package name and the mobile will automatically call the app that should open that link._ {% code overflow="wrap" %} Code executed In order to find the code that will be executed in the App, go to the activity called by the deeplink and search the function onNewIntent. Sensitive info Every time you fin

Documented artifact:

Click me

with alternative

### exfiltration: **Dump Memory - Fridump**

Check if the application is storing sensitive information inside the memory that it shouldn't be storing like passwords or mnemonics. Using Fridump3 you can dump the memory of the app with: This will dump the memory in ./dump folder, and in there you could grep with something like: {% code overflow="wrap" %}

```bash
# With PID
python3 fridump3.py -u 

# With name
frida-ps -Uai
python3 fridump3.py -u ""
```

### exfiltration: **Dump Memory - Fridump** (command 2)

Check if the application is storing sensitive information inside the memory that it shouldn't be storing like passwords or mnemonics. Using Fridump3 you can dump the memory of the app with: This will dump the memory in ./dump folder, and in there you could grep with something like: {% code overflow="wrap" %}

```bash
strings * | grep -E "^[a-z]+ [a-z]+ [a-z]+ [a-z]+ [a-z]+ [a-z]+ [a-z]+ [a-z]+ [a-z]+ [a-z]+ [a-z]+ [a-z]+$"
```

### analysis: **Sensitive data in Keystore**

In Android the Keystore is the best place to store sensitive data, however, with enough privileges it's still possible to access it. As applications tends to store here sensitive data in clear text the pentests should check for it as root user or someones with physical access to the device could be able to steal this data. Even if an app stored date in the keystore, the data should be encrypted. To access the data inside the keystore you could use this Frida script: https://github.com/WithSecure

```bash
frida -U -f com.example.app -l frida-scripts/tracer-cipher.js
```

### exploitation: **Fingerprint/Biometrics Bypass**

Using the following Frida script it could be possible to bypass fingerprint authentication Android applications might be performing in order to protect certain sensitive areas: {% code overflow="wrap" %}

```bash
frida --codeshare krapgras/android-biometric-bypass-update-android-11 -U -f
```

### analysis: **Background Images**

When you put an application in background, Android stores a snapshot of the application so when it's recovered to foreground it starts loading the image before the app so ot looks like the app was loaded faster. However, if this snapshot contains sensitive information, someone with access to the snapshot might steal that info (note that you need root to access it). The snapshots are usually stored around: /data/system_ce/0/snapshots Android provides a way to prevent the screenshot capture by set

```bash
getWindow().setFlags(LayoutParams.FLAG_SECURE, LayoutParams.FLAG_SECURE);
```

### analysis: [MobSF](https://github.com/MobSF/Mobile-Security-Framework-MobSF)

Static analysis Vulnerability assessment of the application using a nice web-based frontend. You can also perform dynamic analysis (but you need to prepare the environment). Notice that MobSF can analyse Android(apk), IOS(ipa) and Windows(apx) applications (_Windows applications must be analyzed from a MobSF installed in a Windows host_).\ Also, if you create a ZIP file with the source code if an Android or an IOS app (go to the root folder of the application, select everything and create a ZIPf

```bash
docker pull opensecurity/mobile-security-framework-mobsf
docker run -it -p 8000:8000 opensecurity/mobile-security-framework-mobsf:latest
```

## Lessons Learned

- Intent Injection is similar to web's Open Redirect issue.
- Exploits involve passing Intent objects as extras, which can be redirected to execute unsafe operations.
- It can expose non-exported components and content providers to attackers.
- WebView’s URL to Intent conversion can facilitate unintended actions.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/android-app-pentesting/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
