# Solution 0x3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-18ED661F7D8BABFD`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_Labs_RENEF_Alternative/Solution_0x3.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_Labs_RENEF_Alternative/Solution_0x3.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Here the app has a Checker class with a static code field and an increase() method. The button checks whether code reached 512; if it did, it shows the flag. Frida simply writes Checker.code.value = 512. Renef has no way to write a static field — Java.use gives wrappers with new/call only. But increase() adds one each time, so calling it 256 times gets us to the same value. Less elegant, same result.

## Concept

Here the app has a Checker class with a static code field and an increase() method. The button checks whether code reached 512; if it did, it shows the flag. Frida simply writes Checker.code.value = 512. Renef has no way to write a static field — Java.use gives wrappers with new/call only. But increase() adds one each time, so calling it 256 times gets us to the same value. Less elegant, same result.

## Objective

Reproduce the documented solution for Solution 0x3 and recover the flag.

## Prerequisites

- A rooted ARM64 Android device with adb access. renef_server running on the device and android-renef-mcp registered in your MCP client. The challenge APK installed (~/github/Frida_Labs/Frida 0x3/Challenge 0x3.apk). Basic jadx/dex skills and small Lua snippets. Important: this is Renef, not Frida. There is no Java.perform, no Interceptor, and no NativeFunction. The scripts below use the Renef Lua AP

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Getting ready
- Challenge 0x3

## Tools

jadx, frida

## Phases

### analysis: Getting ready

Start the app through the MCP with a gated spawn so the script runs before the app's own code: The first renef_exec (including renef_load_script) automatically resumes the gated process. Nothing else needs to be attached.

Documented artifact:
renef_spawn("")
renef_load_script("")

### analysis: Challenge 0x3

Here the app has a Checker class with a static code field and an increase() method. The button checks whether code reached 512; if it did, it shows the flag. Frida simply writes Checker.code.value = 512. Renef has no way to write a static field — Java.use gives wrappers with new/call only. But increase() adds one each time, so calling it 256 times gets us to the same value. Less elegant, same result.

Documented artifact:
-- Shared prelude: teach the agent thread the app classloader so Java.use()
-- resolves app classes (boot classes work without it). Inline this at the top
-- of each challenge script (Renef Lua has no require()).
local AT = Java.use('android/app/ActivityThread')
local app = AT:call('currentApplication', '()Landroid/app/Application;')
local cl = app:call('getClassLoader', '()Ljava/lang/ClassLoader;')
local t = Java.use('java/lang/Thread'):call('currentThread', '()Ljava/lang/Thread;')
t:call('setContextClassLoader', '(Ljava/lang/ClassLoader;)V', cl)

-- Frida Labs 0x3: Checker.code must reach 512. Renef cannot write static
-- fields, but Checker.increase() adds one per call: 256 calls == 512.
local ok, err = pcall(function()
    local checker = Java.use('com/ad2001/frida0x3/Checker')
    for _ = 1, 256 do checker:call('increase', '()V') end
end)
if ok then print('[0x3] increase() called 256 times') else print('[0x3] FAIL: ' .. tostring(err)) end

**Expected:** shows the flag.

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_Labs_RENEF_Alternative/Solution_0x3.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_Labs_RENEF_Alternative/Solution_0x3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
