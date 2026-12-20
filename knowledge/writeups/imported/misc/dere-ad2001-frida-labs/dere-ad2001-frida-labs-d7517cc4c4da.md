# Solution 0x2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7CD10A9A12F871BB`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_Labs_RENEF_Alternative/Solution_0x2.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_Labs_RENEF_Alternative/Solution_0x2.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The app only shows a HOOK ME! TextView and never calls the method we want. Decompilation shows MainActivity.get_flag(I)V: it checks whether the argument is 4919 and, if so, decrypts a flag into the TextView. Since nothing calls it, we have to call it ourselves. Frida does that inside Java.perform and does not worry about threads. Renef runs Lua on its own agent thread; calling an Android UI method from there hangs. The fix is to post a Runnable to the main looper. Java.registerClass gives us a Java class that implements java/lang/Runnable, and Handler.post runs its run() method on the UI thread. The class name again uses slashes: com/ad2001/frida0x2/MainActivity.

## Concept

The app only shows a HOOK ME! TextView and never calls the method we want. Decompilation shows MainActivity.get_flag(I)V: it checks whether the argument is 4919 and, if so, decrypts a flag into the TextView. Since nothing calls it, we have to call it ourselves. Frida does that inside Java.perform and does not worry about threads. Renef runs Lua on its own agent thread; calling an Android UI method from there hangs. The fix is to post a Runnable to the main looper. Java.registerClass gives us a Java class that implements java/lang/Runnable, and Handler.post runs its run() method on the UI thread. The class name again uses slashes: com/ad2001/frida0x2/MainActivity.

## Objective

Reproduce the documented solution for Solution 0x2 and recover the flag.

## Prerequisites

- A rooted ARM64 Android device with adb access. renef_server running on the device and android-renef-mcp registered in your MCP client. The challenge APK installed (~/github/Frida_Labs/Frida 0x2/Challenge 0x2.apk). Basic jadx/dex skills and small Lua snippets. Important: this is Renef, not Frida. There is no Java.perform, no Interceptor, and no NativeFunction. The scripts below use the Renef Lua AP

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Getting ready
- Challenge 0x2

## Tools

jadx, frida

## Phases

### analysis: Getting ready

Start the app through the MCP with a gated spawn so the script runs before the app's own code: The first renef_exec (including renef_load_script) automatically resumes the gated process. Nothing else needs to be attached.

Documented artifact:
renef_spawn("")
renef_load_script("")

### analysis: Challenge 0x2

The app only shows a HOOK ME! TextView and never calls the method we want. Decompilation shows MainActivity.get_flag(I)V: it checks whether the argument is 4919 and, if so, decrypts a flag into the TextView. Since nothing calls it, we have to call it ourselves. Frida does that inside Java.perform and does not worry about threads. Renef runs Lua on its own agent thread; calling an Android UI method from there hangs. The fix is to post a Runnable to the main looper. Java.registerClass gives us a J

Documented artifact:
-- Frida Labs 0x2: call MainActivity.get_flag(4919) from the UI thread.
-- The method decrypts a flag and sets a TextView, so calling it from the
-- agent's background thread hangs/fails on Android; post a Runnable to the
-- main looper instead.

local AT = Java.use('android/app/ActivityThread')
local app = AT:call('currentApplication', '()Landroid/app/Application;')
local cl = app:call('getClassLoader', '()Ljava/lang/ClassLoader;')
local t = Java.use('java/lang/Thread'):call('currentThread', '()Ljava/lang/Thread;')
t:call('setContextClassLoader', '(Ljava/lang/ClassLoader;)V', cl)

local ok, err = pcall(function()
    local worker = Java.registerClass({
        implements = {"java/lang/Runnable"},
        methods = {
            run = function()
                local ok2, err2 = pcall(function()
                    Java.use('com/ad2001/frida0x2/MainActivity'):call('get_flag', '(I)V', 4919)
                end)
                print('[0x2] get_flag(4919) on UI thr

**Expected:** shows a HOOK ME! TextView and never calls the method we want.

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_Labs_RENEF_Alternative/Solution_0x2.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_Labs_RENEF_Alternative/Solution_0x2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
