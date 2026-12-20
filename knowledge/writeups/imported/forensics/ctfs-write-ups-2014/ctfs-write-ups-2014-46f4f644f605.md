# Pico CTF 2014 : Droid App

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8BFC87C37C840DA4`
> Repository: ctfs/write-ups-2014
> Original path: pico-ctf-2014/forensics/droid-app-80/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pico-ctf-2014/forensics/droid-app-80/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Pico CTF 2014
**Difficulty:** 

## Description

We decompile the apk using jadx and recursively grep the output to find any debug information: The last Log function call seems promising, lets try to find mystery: The flag is what_does_the_logchat_say.

## Concept

We decompile the apk using jadx and recursively grep the output to find any debug information: The last Log function call seems promising, lets try to find mystery: The flag is what_does_the_logchat_say.

## Objective

Reproduce the documented solution for Pico CTF 2014 : Droid App and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

jadx

## Phases

### analysis: Write-up

We decompile the apk using jadx and recursively grep the output to find any debug information: The last Log function call seems promising, lets try to find mystery: The flag is what_does_the_logchat_say.

```bash
jadx -x ToasterBot.apk
INFO  - output directory: ToasterBot
INFO  - loading ...
WARN  - Indent < 0
[...]
grep debug -ir .
1∣09ː07∣droid-app-80▶ grep debug -ri ToasterBot
ToasterBot/android/support/v4/app/BackStackRecord.java:            if (FragmentManagerImpl.DEBUG) {
ToasterBot/android/support/v4/app/BackStackRecord.java:                    if (FragmentManagerImpl.DEBUG) {
[...]
ToasterBot/android/support/v7/internal/widget/ListPopupWindow.java:        int maxHeight = getMaxAvailableHeight(getAnchorView(), this.mDropDownVerticalOffset, this.mPopup.getInputMethodMode() == 2 ? true : DEBUG);
ToasterBot/picoapp453/picoctf/com/picoapp/BuildConfig.java:    public static final boolean DEBUG = false;
ToasterBot/picoapp453/picoctf/com/picoapp/ToasterActivity.java:        Log.d("Debug tag", this.mystery);
```

**Expected:** output to find any debug information: The last Log function call seems promising, lets try to find mystery: The flag is what_does_the_logchat_say.

### analysis: Write-up (command 2)

We decompile the apk using jadx and recursively grep the output to find any debug information: The last Log function call seems promising, lets try to find mystery: The flag is what_does_the_logchat_say.

```bash
grep mystery -ri ToasterBot
ToasterBot/picoapp453/picoctf/com/picoapp/ToasterActivity.java:    String mystery;
ToasterBot/picoapp453/picoctf/com/picoapp/ToasterActivity.java:        this.mystery = new String(new char[]{'f', 'l', 'a', 'g', ' ', 'i', 's', ':', ' ', 'w', 'h', 'a', 't', '_', 'd', 'o', 'e', 's', '_', 't', 'h', 'e', '_', 'l', 'o', 'g', 'c', 'a', 't', '_', 's', 'a', 'y'});
ToasterBot/picoapp453/picoctf/com/picoapp/ToasterActivity.java:        Log.d("Debug tag", this.mystery);
```

**Expected:** output to find any debug information: The last Log function call seems promising, lets try to find mystery: The flag is what_does_the_logchat_say.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `pico-ctf-2014/forensics/droid-app-80/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pico-ctf-2014/forensics/droid-app-80/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
