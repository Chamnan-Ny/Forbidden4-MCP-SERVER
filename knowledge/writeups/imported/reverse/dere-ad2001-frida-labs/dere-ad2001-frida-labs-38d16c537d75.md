# Frida 0x4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A64E240DA534B6BC`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_0x4/Solution/Solution.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x4/Solution/Solution.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Let's take a look at our challenge apk. Pretty much nothing. Let's see the decompilation. There's nothing in the MainActivity. Let's inspect the class Check. We can see a method named get_flag; it's a basic XOR function that decodes the text I]FKNtW@]JKPFA\\[NALJr using the key 15. While we could easily solve it, as mentioned before, our goal is to get better with Frida. As we can see, this method is not called anywhere. Also, at the start of the function, it checks if a is equal to 1337. To get the flag, we can call this method and pass the value 1337 as the argument using Frida. We have done this in the previous post but it had a static method.

## Concept

Let's take a look at our challenge apk. Pretty much nothing. Let's see the decompilation. There's nothing in the MainActivity. Let's inspect the class Check. We can see a method named get_flag; it's a basic XOR function that decodes the text I]FKNtW@]JKPFA\\[NALJr using the key 15. While we could easily solve it, as mentioned before, our goal is to get better with Frida. As we can see, this method is not called anywhere. Also, at the start of the function, it checks if a is equal to 1337. To get the flag, we can call this method and pass the value 1337 as the argument using Frida. We have done this in the previous post but it had a static method.

## Objective

Reproduce the documented solution for Frida 0x4 and recover the flag.

## Prerequisites

- Basics of Reverse Engineering using jadx. Ability to understand Java code. Capability to write small JavaScript snippets. Familiarity with adb. Rooted device.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Calling the get_flag()
- Calling the get_flag() (command 2)
- Calling the get_flag() (command 3)

## Tools

jadx, frida

## Phases

### flag_recovery: Calling the get_flag()

Let's see how to call the get_flag method. As we know, this is not a static method, so first, we need to create an instance of the class. Using that instance, we can then call the method. Below is the corresponding Java code: The function will return a string, so we should store that in a variable. Let's see how to do this in frida. In Frida, to create an instance of a Java class, you can use the $new() method. This is a Frida-specific method allows you to instantiate objects of a particular cla

```java
Check ch = new Check();
String flag = ch.get_flag(1337);
```

**Expected:** return a string, so we should store that in a variable.

### flag_recovery: Calling the get_flag() (command 2)

Let's see how to call the get_flag method. As we know, this is not a static method, so first, we need to create an instance of the class. Using that instance, we can then call the method. Below is the corresponding Java code: The function will return a string, so we should store that in a variable. Let's see how to do this in frida. In Frida, to create an instance of a Java class, you can use the $new() method. This is a Frida-specific method allows you to instantiate objects of a particular cla

```javascript
Java.perform(function() {

  var  = Java.use(".");
  var  = .$new(); // Class Object
  .(); // Calling the method

})
```

**Expected:** return a string, so we should store that in a variable.

### flag_recovery: Calling the get_flag() (command 3)

Let's see how to call the get_flag method. As we know, this is not a static method, so first, we need to create an instance of the class. Using that instance, we can then call the method. Below is the corresponding Java code: The function will return a string, so we should store that in a variable. Let's see how to do this in frida. In Frida, to create an instance of a Java class, you can use the $new() method. This is a Frida-specific method allows you to instantiate objects of a particular cla

```javascript
Java.perform(function() {

  var check = Java.use("com.ad2001.frida0x4.Check");

})
```

**Expected:** return a string, so we should store that in a variable.

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_0x4/Solution/Solution.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x4/Solution/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
