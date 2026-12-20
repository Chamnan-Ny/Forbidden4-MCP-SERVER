# Frida 0x9

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D6F5EA9633CD50D`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_0x9/Solution/Solution.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x9/Solution/Solution.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Let's start by installing the application. We only have a button. Let's try clicking it. Okay, let's try using jadx. At the start of the app, we come across the declaration of the native function. The check_flag function is defined in the a0x9 library. This function takes no arguments and returns an integer. When the button is clicked, the return value from the check_flag method is compared with 1337. If they match, it decrypts the flag and displays it. Otherwise, it prints 'Try again'. So to get the flag, we should make the check_flag method return 1337. So why are we wasting time here? Let's decompile the app and analyze the a0x9 library. Let's load this library in ghidra. Surprisingly, there's nothing in this function. It just returns 1. So, to obtain the flag, we can simply hook this method and make it return 1337. Also notice that the name of this function in the native space is Jav

## Concept

Let's start by installing the application. We only have a button. Let's try clicking it. Okay, let's try using jadx. At the start of the app, we come across the declaration of the native function. The check_flag function is defined in the a0x9 library. This function takes no arguments and returns an integer. When the button is clicked, the return value from the check_flag method is compared with 1337. If they match, it decrypts the flag and displays it. Otherwise, it prints 'Try again'. So to get the flag, we should make the check_flag method return 1337. So why are we wasting time here? Let's decompile the app and analyze the a0x9 library. Let's load this library in ghidra. Surprisingly, there's nothing in this function. It just returns 1. So, to obtain the flag, we can simply hook this method and make it return 1337. Also notice that the name of this function in the native space is Jav

## Objective

Reproduce the documented solution for Frida 0x9 and recover the flag.

## Prerequisites

- Basics of Reverse Engineering using jadx. Ability to understand Java code. Capability to write small JavaScript snippets. Familiarity with adb. Rooted device. Basics of x86/ARM64 assembly and reversing.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0x9
- Challenge 0x9 (command 2)
- Challenge 0x9 (command 3)
- Frida 17+ Recommended Approach (Process.attachModuleObserver)

## Tools

ghidra, jadx, frida

## Phases

### analysis: Challenge 0x9

Let's start by installing the application. We only have a button. Let's try clicking it. Okay, let's try using jadx. At the start of the app, we come across the declaration of the native function. The check_flag function is defined in the a0x9 library. This function takes no arguments and returns an integer. When the button is clicked, the return value from the check_flag method is compared with 1337. If they match, it decrypts the flag and displays it. Otherwise, it prints 'Try again'. So to ge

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

**Expected:** returns an integer.

### analysis: Challenge 0x9 (command 2)

Let's start by installing the application. We only have a button. Let's try clicking it. Okay, let's try using jadx. At the start of the app, we come across the declaration of the native function. The check_flag function is defined in the a0x9 library. This function takes no arguments and returns an integer. When the button is clicked, the return value from the check_flag method is compared with 1337. If they match, it decrypts the flag and displays it. Otherwise, it prints 'Try again'. So to ge

```javascript
var check_flag = Process.getModuleByName("liba0x9.so").enumerateExports()[0]['address']
Interceptor.attach(check_flag, {
    onEnter: function (args) {

    },
    onLeave: function (retval) {

    }
});
```

**Expected:** returns an integer.

### analysis: Challenge 0x9 (command 3)

Let's start by installing the application. We only have a button. Let's try clicking it. Okay, let's try using jadx. At the start of the app, we come across the declaration of the native function. The check_flag function is defined in the a0x9 library. This function takes no arguments and returns an integer. When the button is clicked, the return value from the check_flag method is compared with 1337. If they match, it decrypts the flag and displays it. Otherwise, it prints 'Try again'. So to ge

```javascript
var check_flag = Process.getModuleByName("liba0x9.so").enumerateExports()[0]['address']
Interceptor.attach(check_flag, {
    onEnter: function () {

    },
    onLeave: function (retval) {
        console.log("Original return value :" + retval);
        retval.replace(1337)  // changing the return value to 1337.
    }
});
```

**Expected:** returns an integer.

### analysis: Frida 17+ Recommended Approach (Process.attachModuleObserver)

In Frida 17+, the recommended way to hook functions in libraries that may not be loaded yet is to use Process.attachModuleObserver(). This ensures the hook is installed as soon as the module is loaded, before any code in it can execute. Let's run this script and see what happens. Let's click on the button and see if we get our flag. And we got our flag easily.

```javascript
Process.attachModuleObserver({
    onAdded: function(module) {
        if (module.name === "liba0x9.so") {
            var checkFlagAddr = module.findExportByName("Java_com_ad2001_a0x9_MainActivity_check_1flag");
            if (checkFlagAddr) {
                Interceptor.attach(checkFlagAddr, {
                    onEnter: function(args) {
                        console.log(" check_flag is being called!");
                    },
                    onLeave: function(returnValue) {
                        returnValue.replace(1337);
                    }
                });
            }
        }
    },
    onRemoved: function(module) {}
});
```

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_0x9/Solution/Solution.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x9/Solution/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
