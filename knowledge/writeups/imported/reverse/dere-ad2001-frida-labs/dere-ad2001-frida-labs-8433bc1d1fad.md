# Frida 0x7

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C555E0C2AE6F66BA`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_0x7/Solution/Solution.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x7/Solution/Solution.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge is similar to challenge 0x5, but there's a tiny difference. In this challenge, we will learn how to hook the constructor. So let's install the apk. Ah yes... Our plain old "Hello World!" . Let's use jadx to see the decompilation. We can observe a similar pattern to our previous challenges, but this time the flag method is called! However, as the values of num1 and num2 don't satisfy the if condition, so we won't get the flag. Let's take a look at the Checker method. This time, we have a constructor that takes two integer values. These values are assigned to the local variables num1 and num2. To obtain the flag, num1 and num2 should be greater than 512. One way to solve this is by obtaining an instance or creating an instance of the Checker class and changing the values of the variables. Then, we can get the instance of the MainActivity and call the flag function with the i

## Concept

This challenge is similar to challenge 0x5, but there's a tiny difference. In this challenge, we will learn how to hook the constructor. So let's install the apk. Ah yes... Our plain old "Hello World!" . Let's use jadx to see the decompilation. We can observe a similar pattern to our previous challenges, but this time the flag method is called! However, as the values of num1 and num2 don't satisfy the if condition, so we won't get the flag. Let's take a look at the Checker method. This time, we have a constructor that takes two integer values. These values are assigned to the local variables num1 and num2. To obtain the flag, num1 and num2 should be greater than 512. One way to solve this is by obtaining an instance or creating an instance of the Checker class and changing the values of the variables. Then, we can get the instance of the MainActivity and call the flag function with the i

## Objective

Reproduce the documented solution for Frida 0x7 and recover the flag.

## Prerequisites

- Basics of Reverse Engineering using jadx. Ability to understand Java code. Capability to write small JavaScript snippets. Familiarity with adb. Rooted device.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0x7
- Challenge 0x7 (command 2)
- Challenge 0x7 (command 3)
- Hooking the constructor

## Tools

jadx, frida

## Phases

### analysis: Challenge 0x7

This challenge is similar to challenge 0x5, but there's a tiny difference. In this challenge, we will learn how to hook the constructor. So let's install the apk. Ah yes... Our plain old "Hello World!" . Let's use jadx to see the decompilation. We can observe a similar pattern to our previous challenges, but this time the flag method is called! However, as the values of num1 and num2 don't satisfy the if condition, so we won't get the flag. Let's take a look at the Checker method. This time, we

```java
public void flag(Checker A) throws NoSuchPaddingException, NoSuchAlgorithmException, InvalidKeyException, IllegalBlockSizeException, BadPaddingException {
    if (A.num1 > 512 && 512 < A.num2) {
        ...
        ...
        ...
    }
}
```

### analysis: Challenge 0x7 (command 2)

This challenge is similar to challenge 0x5, but there's a tiny difference. In this challenge, we will learn how to hook the constructor. So let's install the apk. Ah yes... Our plain old "Hello World!" . Let's use jadx to see the decompilation. We can observe a similar pattern to our previous challenges, but this time the flag method is called! However, as the values of num1 and num2 don't satisfy the if condition, so we won't get the flag. Let's take a look at the Checker method. This time, we

```javascript
var checker_obj = checker.$new(600, 600); // Class Object
```

### analysis: Challenge 0x7 (command 3)

This challenge is similar to challenge 0x5, but there's a tiny difference. In this challenge, we will learn how to hook the constructor. So let's install the apk. Ah yes... Our plain old "Hello World!" . Let's use jadx to see the decompilation. We can observe a similar pattern to our previous challenges, but this time the flag method is called! However, as the values of num1 and num2 don't satisfy the if condition, so we won't get the flag. Let's take a look at the Checker method. This time, we

```javascript
Java.performNow(function() {
  Java.choose('com.ad2001.frida0x7.MainActivity', {
    onMatch: function(instance) {
    console.log("Instance found");

    var checker = Java.use("com.ad2001.frida0x7.Checker");
    var checker_obj  = checker.$new(600, 600); // Class Object
    instance.flag(checker_obj); // invoking the get_flag method
  },
    onComplete: function() {}
  });
});
```

### analysis: Hooking the constructor

Note: This doesn't work for ARM64 devices - https://github.com/frida/frida/issues/1575 It's very easy to hook the constructor. it's similar to hooking a method. Let me provide you a template. As we can see for hooking the constructor, we can use the $init keyword. Let's try to hook the constructor Checker method. Okay, now let's call the original constructor with the values greater than 512, so that they will be assigned to num1 and num2. This is similar to calling the original method we did bef

```javascript
Java.perform(function() {
  var  = Java.use(".");
  .$init.implementation = function(){

    /*

    */

  }
});
```

### analysis: Hooking the constructor (command 2)

Note: This doesn't work for ARM64 devices - https://github.com/frida/frida/issues/1575 It's very easy to hook the constructor. it's similar to hooking a method. Let me provide you a template. As we can see for hooking the constructor, we can use the $init keyword. Let's try to hook the constructor Checker method. Okay, now let's call the original constructor with the values greater than 512, so that they will be assigned to num1 and num2. This is similar to calling the original method we did bef

```javascript
Java.perform(function() {
  var a =  Java.use("com.ad2001.frida0x7.Checker");
  a.$init.implementation = function(param){
    // TODO
  }
});
```

### analysis: Hooking the constructor (command 3)

Note: This doesn't work for ARM64 devices - https://github.com/frida/frida/issues/1575 It's very easy to hook the constructor. it's similar to hooking a method. Let me provide you a template. As we can see for hooking the constructor, we can use the $init keyword. Let's try to hook the constructor Checker method. Okay, now let's call the original constructor with the values greater than 512, so that they will be assigned to num1 and num2. This is similar to calling the original method we did bef

```javascript
Java.perform(function() {
  var a =  Java.use("com.ad2001.frida0x7.Checker");
  a.$init.implementation = function(param){
    this.$init(600, 600);
  }
});
```

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_0x7/Solution/Solution.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x7/Solution/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
