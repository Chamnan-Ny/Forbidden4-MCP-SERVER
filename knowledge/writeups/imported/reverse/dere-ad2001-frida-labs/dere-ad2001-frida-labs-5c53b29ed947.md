# Frida 0x8

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A78E1DB1D3A34392`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_0x8/Solution/Solution.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x8/Solution/Solution.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

This apk is different than the challenges we did before. This time we are dealing with the libraries in the native space. The Android NDK (Native Development Kit) allows developers to add native code, written in languages like C and C++, into Android applications. These native codes are bundled as libraries or shared objects (.so), allowing for the optimization of performance-critical components and providing developers with greater control over memory management. In this scenario, we will utilize Frida to perform hooking into these libraries. Let's take a look at our application. Well, we have editText, Let's input something. No luck. Let's see what's happening in jadx. At the beginning we see the declaration of the native funtion cmpstr. The cmpstr function takes a string as its argument and returns an integer. It's loading the native library frida0x8 into the memory. Let's see what's

## Concept

This apk is different than the challenges we did before. This time we are dealing with the libraries in the native space. The Android NDK (Native Development Kit) allows developers to add native code, written in languages like C and C++, into Android applications. These native codes are bundled as libraries or shared objects (.so), allowing for the optimization of performance-critical components and providing developers with greater control over memory management. In this scenario, we will utilize Frida to perform hooking into these libraries. Let's take a look at our application. Well, we have editText, Let's input something. No luck. Let's see what's happening in jadx. At the beginning we see the declaration of the native funtion cmpstr. The cmpstr function takes a string as its argument and returns an integer. It's loading the native library frida0x8 into the memory. Let's see what's

## Objective

Reproduce the documented solution for Frida 0x8 and recover the flag.

## Prerequisites

- Basics of Reverse Engineering using jadx. Ability to understand Java code. Capability to write small JavaScript snippets. Familiarity with adb. Rooted device. Basics of x86/ARM64 assembly and reversing.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0x8
- Challenge 0x8 (command 2)
- Challenge 0x8 (command 3)
- Hooking the native functions

## Tools

python, strings, file, ghidra, jadx, frida

## Phases

### analysis: Challenge 0x8

This apk is different than the challenges we did before. This time we are dealing with the libraries in the native space. The Android NDK (Native Development Kit) allows developers to add native code, written in languages like C and C++, into Android applications. These native codes are bundled as libraries or shared objects (.so), allowing for the optimization of performance-critical components and providing developers with greater control over memory management. In this scenario, we will utili

```java
public native int cmpstr(String str);

static {
    System.loadLibrary("frida0x8");
}
```

**Expected:** we see the declaration of the native funtion cmpstr.

### analysis: Challenge 0x8 (command 2)

This apk is different than the challenges we did before. This time we are dealing with the libraries in the native space. The Android NDK (Native Development Kit) allows developers to add native code, written in languages like C and C++, into Android applications. These native codes are bundled as libraries or shared objects (.so), allowing for the optimization of performance-critical components and providing developers with greater control over memory management. In this scenario, we will utili

```java
button.setOnClickListener(new View.OnClickListener() { // from class: com.ad2001.frida0x8.MainActivity.1
    @Override // android.view.View.OnClickListener
    public void onClick(View v) {
        String ip = MainActivity.this.edt.getText().toString();
        int res = MainActivity.this.cmpstr(ip);
        if (res == 1) {
            Toast.makeText(MainActivity.this, "YEY YOU GOT THE FLAG " + ip, 1).show();
        } else {
            Toast.makeText(MainActivity.this, "TRY AGAIN", 1).show();
        }
    }
});
```

**Expected:** we see the declaration of the native funtion cmpstr.

### analysis: Challenge 0x8 (command 3)

This apk is different than the challenges we did before. This time we are dealing with the libraries in the native space. The Android NDK (Native Development Kit) allows developers to add native code, written in languages like C and C++, into Android applications. These native codes are bundled as libraries or shared objects (.so), allowing for the optimization of performance-critical components and providing developers with greater control over memory management. In this scenario, we will utili

```c
#include 
#include 
#include 
#include 

extern "C"
JNIEXPORT jint JNICALL
Java_com_ad2001_frida0x8_MainActivity_cmpstr(JNIEnv *env, jobject thiz, jstring str) {
    const char *inputStr = env->GetStringUTFChars(str, 0);
    const char *hardcoded = "GSJEB|OBUJWF`MBOE~";
    char password[100];

    for (int i = 0; i ReleaseStringUTFChars(str, inputStr);

    // Returning result: 1 if equal, 0 if not equal
    return (result == 0) ? 1 : 0;
}
```

**Expected:** we see the declaration of the native funtion cmpstr.

### analysis: Hooking the native functions

Now we have an idea about the code. Let's see how to solve this using frida. We can solve this challenge by hooking the strcmp function and dumping it's arguments. I will explain this later. To hook native functions, we can use the Interceptor API. Now, let's see the template for this. Interceptor.attach: Attaches a callback to the specified function address. The targetAddress should be address of the native function we want to hook. onEnter: This callback is called when the hooked function is e

```javascript
Interceptor.attach(targetAddress, {
    onEnter: function (args) {
        console.log('Entering ' + functionName);
        // Modify or log arguments if needed
    },
    onLeave: function (retval) {
        console.log('Leaving ' + functionName);
        // Modify or log return value if needed
    }
});
```

**Expected:** return value (retval).

### enumeration: Process.getModuleByName().enumerateImports()

Similar to enumerateExports() we have the enumerateImports()that will give us the imports of a module. Let's try this to get all the imports from libfrida0x8.so. We see our strcmp function in the results. Let's get its address. Okay now we are familiar with these API's let's move on to solving this challenge. As we have already examined the source code/pseudo-code, we know that the string from the EditText is compared with another string using the strcmp() function. We also understand that the f

```javascript
Interceptor.attach(targetAddress, {
    onEnter: function (args) {
        // Modify or log arguments if needed
    },
    onLeave: function (retval) {
        // Modify or log return value if needed
    }
});
```

**Expected:** [Android Emulator 5554::com.ad2001.frida0x8 ]-> Process.getModuleByName("libfrida0x8.so").enumerateImports()[4]['address']
"0xf0684840"
...
[Android Emulator 5554::com.ad2001.frida0x8 ]-> Process.getModuleByName("libc.so").findExportByName("strcmp");
"0xf0684840"

### enumeration: Process.getModuleByName().enumerateImports() (command 2)

Similar to enumerateExports() we have the enumerateImports()that will give us the imports of a module. Let's try this to get all the imports from libfrida0x8.so. We see our strcmp function in the results. Let's get its address. Okay now we are familiar with these API's let's move on to solving this challenge. As we have already examined the source code/pseudo-code, we know that the string from the EditText is compared with another string using the strcmp() function. We also understand that the f

```javascript
var strcmp_adr =  Process.getModuleByName("libc.so").findExportByName("strcmp");
Interceptor.attach(strcmp_adr, {
    onEnter: function (args) {
        // Modify or log arguments if needed
    },
    onLeave: function (retval) {
        // Modify or log return value if needed
    }
});
```

**Expected:** [Android Emulator 5554::com.ad2001.frida0x8 ]-> Process.getModuleByName("libfrida0x8.so").enumerateImports()[4]['address']
"0xf0684840"
...
[Android Emulator 5554::com.ad2001.frida0x8 ]-> Process.getModuleByName("libc.so").findExportByName("strcmp");
"0xf0684840"

### enumeration: Process.getModuleByName().enumerateImports() (command 3)

Similar to enumerateExports() we have the enumerateImports()that will give us the imports of a module. Let's try this to get all the imports from libfrida0x8.so. We see our strcmp function in the results. Let's get its address. Okay now we are familiar with these API's let's move on to solving this challenge. As we have already examined the source code/pseudo-code, we know that the string from the EditText is compared with another string using the strcmp() function. We also understand that the f

```javascript
var strcmp_adr =  Process.getModuleByName("libc.so").findExportByName("strcmp");
Interceptor.attach(strcmp_adr, {
    onEnter: function (args) {

      console.log("Hooking the strcmp function");

    },
    onLeave: function (retval) {
        // Modify or log return value if needed
    }
});
```

**Expected:** [Android Emulator 5554::com.ad2001.frida0x8 ]-> Process.getModuleByName("libfrida0x8.so").enumerateImports()[4]['address']
"0xf0684840"
...
[Android Emulator 5554::com.ad2001.frida0x8 ]-> Process.getModuleByName("libc.so").findExportByName("strcmp");
"0xf0684840"

### analysis: Frida 17+ Recommended Approach (Process.attachModuleObserver)

In Frida 17+, the recommended way to hook functions in libraries that may not be loaded yet is to use Process.attachModuleObserver(). This ensures the hook is installed as soon as the module is loaded, before any code in it can execute. Let's run it. Woah we got the flag. Let's input this in our app and see. So this is how you can use frida to hook functions in the native space. We will using this in the next couple of challenges.

```javascript
Process.attachModuleObserver({
    onAdded: function (module) {
        if (module.name === "libfrida0x8.so") {
            var strcmp_adr = module.findExportByName("strcmp");
            Interceptor.attach(strcmp_adr, {
                onEnter: function (args) {
                    if (args[0].isNull() || args[1].isNull()) return;
                    var str1 = args[0].readCString();
                    var str2 = args[1].readCString();
                    if (str1 === "Hello") {
                        console.log(" Our Input: " + str1 + "  Secret: " + str2);
                    }
                }
            });
        }
    },
    onRemoved: function (module) {}
});
```

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_0x8/Solution/Solution.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x8/Solution/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
