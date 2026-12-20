# Solution 0x1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16259C48148EE809`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_Labs_RENEF_Alternative/Solution_0x1.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_Labs_RENEF_Alternative/Solution_0x1.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

If you open the app you get an input box and a Submit button. The decompiled MainActivity has get_random()I and check(II)V. The button handler passes a random number and your input to check, which compares the input with random * 2 + 4. The Frida solution hooks get_random() and returns a known value. On this device that hook does not fire — the tiny static method gets inlined by ART into check, so the app never calls the method we patched. What does fire is a hook on check(II)V; its second argument is the random number. We log it, work out the answer, and submit it on a second click. The Renef template for a method hook is: Note the Java class uses slashes instead of dots and the full JNI signature is required. Here is the real script:

## Concept

If you open the app you get an input box and a Submit button. The decompiled MainActivity has get_random()I and check(II)V. The button handler passes a random number and your input to check, which compares the input with random * 2 + 4. The Frida solution hooks get_random() and returns a known value. On this device that hook does not fire — the tiny static method gets inlined by ART into check, so the app never calls the method we patched. What does fire is a hook on check(II)V; its second argument is the random number. We log it, work out the answer, and submit it on a second click. The Renef template for a method hook is: Note the Java class uses slashes instead of dots and the full JNI signature is required. Here is the real script:

## Objective

Reproduce the documented solution for Solution 0x1 and recover the flag.

## Prerequisites

- A rooted ARM64 Android device with adb access. renef_server running on the device and android-renef-mcp registered in your MCP client. The challenge APK installed (~/github/Frida_Labs/Frida 0x1/Challenge 0x1.apk). Basic jadx/dex skills and small Lua snippets. Important: this is Renef, not Frida. There is no Java.perform, no Interceptor, and no NativeFunction. The scripts below use the Renef Lua AP

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Getting ready
- Challenge 0x1
- Challenge 0x1 (command 2)

## Tools

jadx, frida

## Phases

### analysis: Getting ready

Start the app through the MCP with a gated spawn so the script runs before the app's own code: The first renef_exec (including renef_load_script) automatically resumes the gated process. Nothing else needs to be attached.

Documented artifact:
renef_spawn("")
renef_load_script("")

### analysis: Challenge 0x1

If you open the app you get an input box and a Submit button. The decompiled MainActivity has get_random()I and check(II)V. The button handler passes a random number and your input to check, which compares the input with random * 2 + 4. The Frida solution hooks get_random() and returns a known value. On this device that hook does not fire — the tiny static method gets inlined by ART into check, so the app never calls the method we patched. What does fire is a hook on check(II)V; its second argum

Documented artifact:
hook("class/name/Here", "methodName", "(signature)V", {
  onEnter = function(args) ... end,
  onLeave = function(retval) ... end,
})

**Expected:** returns a known value.

### analysis: Challenge 0x1 (command 2)

If you open the app you get an input box and a Submit button. The decompiled MainActivity has get_random()I and check(II)V. The button handler passes a random number and your input to check, which compares the input with random * 2 + 4. The Frida solution hooks get_random() and returns a known value. On this device that hook does not fire — the tiny static method gets inlined by ART into check, so the app never calls the method we patched. What does fire is a hook on check(II)V; its second argum

Documented artifact:
-- Frida Labs 0x1 — hook a Java method and override its return value.
-- MainActivity.get_random()I supplies the random number passed to check(II)V.
-- check() compares input against random*2+4; forcing 100 means 204 is correct.

-- Renef's agent thread needs the app classloader before Java.use() can resolve
-- app classes (boot classes work without this).
local AT = Java.use('android/app/ActivityThread')
local app = AT:call('currentApplication', '()Landroid/app/Application;')
local cl = app:call('getClassLoader', '()Ljava/lang/ClassLoader;')
local t = Java.use('java/lang/Thread'):call('currentThread', '()Ljava/lang/Thread;')
t:call('setContextClassLoader', '(Ljava/lang/ClassLoader;)V', cl)

-- ART inlines the tiny static get_random()I into check(), so hooking that
-- static method does not intercept the UI path. Instead hook check(II)V
-- (an instance method, verified to fire) and log its random argument: the
-- correct input is random*2+4. Re-entering check() f

**Expected:** returns a known value.

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_Labs_RENEF_Alternative/Solution_0x1.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_Labs_RENEF_Alternative/Solution_0x1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
