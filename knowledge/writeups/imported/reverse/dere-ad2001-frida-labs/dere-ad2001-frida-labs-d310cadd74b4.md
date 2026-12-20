# Frida 0xA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D170836DE10A6074`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_0xA/Solution/Solution.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0xA/Solution/Solution.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Let's start by installing the application. As usual let's use jadx. This is exactly like our previous apk but this time the apk is developed in kotlin. We can see it's loading the frida0xa library at the bottom. We can also see a JNI method at the beginning. This function returns a string. We see that the app calls this method from the frida0xa.so library and sets the text in the TextView. This is the text "Hello Hackers," which is then displayed in our TextView. Okay let's decompile this apk using apktool and examine the library. Let's load this into ghidra. It's done analyzing. Now let's see the functions. We have two functions. get_flag() Java_com_ad2001_frida0xa_MainActivity_stringFromJNI() We already know that our textview is calling the stringFromJNI() method to set the text "Hello Hackers". You can confirm this by checking the decompilation. The next function is the get_flag() met

## Concept

Let's start by installing the application. As usual let's use jadx. This is exactly like our previous apk but this time the apk is developed in kotlin. We can see it's loading the frida0xa library at the bottom. We can also see a JNI method at the beginning. This function returns a string. We see that the app calls this method from the frida0xa.so library and sets the text in the TextView. This is the text "Hello Hackers," which is then displayed in our TextView. Okay let's decompile this apk using apktool and examine the library. Let's load this into ghidra. It's done analyzing. Now let's see the functions. We have two functions. get_flag() Java_com_ad2001_frida0xa_MainActivity_stringFromJNI() We already know that our textview is calling the stringFromJNI() method to set the text "Hello Hackers". You can confirm this by checking the decompilation. The next function is the get_flag() met

## Objective

Reproduce the documented solution for Frida 0xA and recover the flag.

## Prerequisites

- Basics of Reverse Engineering using jadx. Ability to understand Java code. Capability to write small JavaScript snippets. Familiarity with adb. Rooted device. Basics of x86/ARM64 assembly and reversing.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0xA
- Calling the native function
- Calling the native function (command 2)
- Calling the native function (command 3)

## Tools

ghidra, jadx, frida

## Phases

### analysis: Challenge 0xA

Let's start by installing the application. As usual let's use jadx. This is exactly like our previous apk but this time the apk is developed in kotlin. We can see it's loading the frida0xa library at the bottom. We can also see a JNI method at the beginning. This function returns a string. We see that the app calls this method from the frida0xa.so library and sets the text in the TextView. This is the text "Hello Hackers," which is then displayed in our TextView. Okay let's decompile this apk us

```java
static {
    System.loadLibrary("frida0xa");
}
```

**Expected:** returns a string.

### analysis: Calling the native function

You won't believe how simple this is. Let me provide a template. Let me explain this line by line. To call a native function in frida, we need an NativePointer object. We should the pass the address of the native function we want to call to the NativePointer constructor. Next, we will create the NativeFunction object , this represents the actual native function we want to call. It creates a JavaScript wrapper around a native function, allowing us to call that native function from frida. The firs

```javascript
var native_adr = new NativePointer();
const native_function = new NativeFunction(native_adr, '', ['argument_data_type']);
native_function();
```

**Expected:** [Android Emulator 5554::com.ad2001.frida0xa ]-> Process.getModuleByName("libfrida0xa.so").base
"0xc1859000"
...
[Android Emulator 5554::com.ad2001.frida0xa ]-> Process.getModuleByName("libfrida0xa.so").base.add(0x18BB0)
"0xc1871bb0"
[Android Emulator 5554::com.ad2001.frida0xa ]->

### analysis: Calling the native function (command 2)

You won't believe how simple this is. Let me provide a template. Let me explain this line by line. To call a native function in frida, we need an NativePointer object. We should the pass the address of the native function we want to call to the NativePointer constructor. Next, we will create the NativeFunction object , this represents the actual native function we want to call. It creates a JavaScript wrapper around a native function, allowing us to call that native function from frida. The firs

```javascript
var native_adr = new NativePointer();
```

**Expected:** [Android Emulator 5554::com.ad2001.frida0xa ]-> Process.getModuleByName("libfrida0xa.so").base
"0xc1859000"
...
[Android Emulator 5554::com.ad2001.frida0xa ]-> Process.getModuleByName("libfrida0xa.so").base.add(0x18BB0)
"0xc1871bb0"
[Android Emulator 5554::com.ad2001.frida0xa ]->

### analysis: Calling the native function (command 3)

You won't believe how simple this is. Let me provide a template. Let me explain this line by line. To call a native function in frida, we need an NativePointer object. We should the pass the address of the native function we want to call to the NativePointer constructor. Next, we will create the NativeFunction object , this represents the actual native function we want to call. It creates a JavaScript wrapper around a native function, allowing us to call that native function from frida. The firs

```javascript
const native_function = new NativeFunction(native_adr, '', ['argument_data_type']);
```

**Expected:** [Android Emulator 5554::com.ad2001.frida0xa ]-> Process.getModuleByName("libfrida0xa.so").base
"0xc1859000"
...
[Android Emulator 5554::com.ad2001.frida0xa ]-> Process.getModuleByName("libfrida0xa.so").base.add(0x18BB0)
"0xc1871bb0"
[Android Emulator 5554::com.ad2001.frida0xa ]->

### analysis: Frida 17+ Recommended Approach (Process.attachModuleObserver)

In Frida 17+, the recommended way to call native functions in libraries that may not be loaded yet is to use Process.attachModuleObserver(). This ensures the function is called as soon as the module is loaded. Let's run frida and try this script. Luckily there are no errors. Let's check the logs. Yay! We got the flag. Frida is indeed awesome :)

```javascript
Process.attachModuleObserver({
    onAdded: function(module) {
        if (module.name === "libfrida0xa.so") {
            console.log("libfrida0xa.so found at: " + module.base);
            var offset = 0x1dd60;
            var getFlagAddr = module.base.add(offset);

            if (getFlagAddr) {
                console.log("Success! Function address: " + getFlagAddr);
                var get_flag = new NativeFunction(getFlagAddr, 'void', ['int', 'int']);
                get_flag(1, 2);
                console.log("Done. Check Logcat for the 'Decrypted Flag' message.");
            } else {
                console.log("Failed to locate the function.");
            }
        }
    },
    onRemoved: function(module) {}
});
```

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_0xA/Solution/Solution.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0xA/Solution/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
