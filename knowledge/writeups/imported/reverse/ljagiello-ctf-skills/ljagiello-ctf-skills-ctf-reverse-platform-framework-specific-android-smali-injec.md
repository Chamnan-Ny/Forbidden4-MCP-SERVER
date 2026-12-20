# CTF Reverse - Platform & Framework-Specific Techniques - Android Smali Injection to Defeat LocalBroadcastManager (TAMUctf 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8508E5C5B7552BF1`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-platforms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#android-smali-injection-to-defeat-localbroadcastmanager-tamuctf-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Local News): APK registers a BroadcastReceiver through LocalBroadcastManager.getInstance(this).registerReceiver(...) that only decodes the flag when triggered by the app itself. External adb shell am broadcast is silently dropped because local broadcasts never leave the process:

## Concept

Apply the documented Android Smali Injection to Defeat LocalBroadcastManager (TAMUctf 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented Android Smali Injection to Defeat LocalBroadcastManager (TAMUctf 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (Local News): APK registers a BroadcastReceiver through LocalBroadcastManager.getInstance(this).registerReceiver(...) that only decodes the flag when triggered by the app itself. E
- Android Smali Injection to Defeat LocalBroadcastManager (TAMUctf 2019)

## Tools

strings

## Phases

### analysis: Recognize Android Smali Injection to Defeat LocalBroadcastManager (TAMUctf 2019)

(Local News): APK registers a BroadcastReceiver through LocalBroadcastManager.getInstance(this).registerReceiver(...) that only decodes the flag when triggered by the app itself. External adb shell am broadcast is silently dropped because local broadcasts never leave the process:

### exploitation: Android Smali Injection to Defeat LocalBroadcastManager (TAMUctf 2019)

Apply the documented android smali injection to defeat localbroadcastmanager (tamuctf 2019) technique with challenge-specific parameters and inspect the result.

```bash
adb shell cmd package query-receivers --brief -a com.tamu.ctf.START
# No receivers found
```

### analysis: Android Smali Injection to Defeat LocalBroadcastManager (TAMUctf 2019) (implementation 2)

Apply the documented android smali injection to defeat localbroadcastmanager (tamuctf 2019) technique with challenge-specific parameters and inspect the result.

Documented artifact:
# Inside MainActivity.smali, inserted before the final return of onCreate():
const/4 v1, 0x0
invoke-static {v1}, Lio/michaelrocks/paranoid/Deobfuscator$app$Debug;->getString(I)Ljava/lang/String;
move-result-object v1
invoke-static {v1, v1}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I

### analysis: Android Smali Injection to Defeat LocalBroadcastManager (TAMUctf 2019) (implementation 3)

Apply the documented android smali injection to defeat localbroadcastmanager (tamuctf 2019) technique with challenge-specific parameters and inspect the result.

```bash
apktool d app.apk -o app
# patch MainActivity.smali ...
apktool b app -o app/dist/app.apk
jarsigner -keystore ~/.android/debug.keystore -storepass android \
  app/dist/app.apk androiddebugkey
adb install -r app/dist/app.apk
adb logcat | grep -i flag
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-platforms.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#android-smali-injection-to-defeat-localbroadcastmanager-tamuctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
