# Frida 0x5

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E696DEDA6B703218`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_0x5/Solution/Solution.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x5/Solution/Solution.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** Unknown
**Difficulty:** 

## Description

Let's begin our challenge. I hope you have already installed this application. Just like other challenges, there's nothing in the UI. Let's see what we can find in Jadx. In the MainActivity, there is a method called flag that is not called anywhere in the program. This method decrypts the flag and sets it in the TextView. Additionally, note that we have to pass the value 1337 as an argument to bypass the if check. We encountered a similar situation in our previous post, but this time, it's within the MainActivity. Why not create another instance of MainActivity and call this method? Let's give that a try. Package name : com.ad2001.frida0x5 Class name : MainActivity Function name : flag Let's review the template again. Let's start frida. Well, it crashed. So what's the reason for this? Creating an instance of MainActivity or any Android component directly using Frida can be tricky due to

## Concept

Let's begin our challenge. I hope you have already installed this application. Just like other challenges, there's nothing in the UI. Let's see what we can find in Jadx. In the MainActivity, there is a method called flag that is not called anywhere in the program. This method decrypts the flag and sets it in the TextView. Additionally, note that we have to pass the value 1337 as an argument to bypass the if check. We encountered a similar situation in our previous post, but this time, it's within the MainActivity. Why not create another instance of MainActivity and call this method? Let's give that a try. Package name : com.ad2001.frida0x5 Class name : MainActivity Function name : flag Let's review the template again. Let's start frida. Well, it crashed. So what's the reason for this? Creating an instance of MainActivity or any Android component directly using Frida can be tricky due to

## Objective

Reproduce the documented solution for Frida 0x5 and recover the flag.

## Prerequisites

- Basics of Reverse Engineering using jadx. Ability to understand Java code. Capability to write small JavaScript snippets. Familiarity with adb. Rooted device.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0x5
- Challenge 0x5 (command 2)
- Challenge 0x5 (command 3)
- Invoking methods on an existing instance

## Tools

file, jadx, frida

## Phases

### analysis: Challenge 0x5

Let's begin our challenge. I hope you have already installed this application. Just like other challenges, there's nothing in the UI. Let's see what we can find in Jadx. In the MainActivity, there is a method called flag that is not called anywhere in the program. This method decrypts the flag and sets it in the TextView. Additionally, note that we have to pass the value 1337 as an argument to bypass the if check. We encountered a similar situation in our previous post, but this time, it's withi

```javascript
Java.perform(function() {

  var  = Java.use(".");
  var  = .$new(); // Class Object
  .(); // Calling the method

})
```

### analysis: Challenge 0x5 (command 2)

Let's begin our challenge. I hope you have already installed this application. Just like other challenges, there's nothing in the UI. Let's see what we can find in Jadx. In the MainActivity, there is a method called flag that is not called anywhere in the program. This method decrypts the flag and sets it in the TextView. Additionally, note that we have to pass the value 1337 as an argument to bypass the if check. We encountered a similar situation in our previous post, but this time, it's withi

```javascript
Java.perform(function() {

  var a = Java.use("com.ad2001.frida0x5.MainActivity");
  var main_act = a.$new(); // Class Object
  main_act.flag(1337); // Calling the method

})
```

### analysis: Challenge 0x5 (command 3)

Let's begin our challenge. I hope you have already installed this application. Just like other challenges, there's nothing in the UI. Let's see what we can find in Jadx. In the MainActivity, there is a method called flag that is not called anywhere in the program. This method decrypts the flag and sets it in the TextView. Additionally, note that we have to pass the value 1337 as an argument to bypass the if check. We encountered a similar situation in our previous post, but this time, it's withi

```bash
frida -U -f com.ad2001.frida0x5
```

### analysis: Invoking methods on an existing instance

For invoking methods on an existing instance can be easily done by frida. For this we will be using two APIs. Java.performNow : function that is used to execute code within the context of the Java runtime. Java.choose: enumerates through instances of the specified Java class (provided as the first argument) at runtime. Let me show you a template. There are two callbacks in this: onMatch The onMatch callback function is executed for each instance of the specified class found during the Java.choos

```javascript
Java.performNow(function() {
  Java.choose('.', {
    onMatch: function(instance) {
      // TODO
    },
    onComplete: function() {}
  });
});
```

**Expected:** show you a template.

### analysis: Invoking methods on an existing instance (command 2)

For invoking methods on an existing instance can be easily done by frida. For this we will be using two APIs. Java.performNow : function that is used to execute code within the context of the Java runtime. Java.choose: enumerates through instances of the specified Java class (provided as the first argument) at runtime. Let me show you a template. There are two callbacks in this: onMatch The onMatch callback function is executed for each instance of the specified class found during the Java.choos

```javascript
Java.performNow(function() {
  Java.choose('com.ad2001.frida0x5.MainActivity', {
    onMatch: function(instance) {
      // TODO
    },
    onComplete: function() {}
  });
});
```

**Expected:** show you a template.

### analysis: Invoking methods on an existing instance (command 3)

For invoking methods on an existing instance can be easily done by frida. For this we will be using two APIs. Java.performNow : function that is used to execute code within the context of the Java runtime. Java.choose: enumerates through instances of the specified Java class (provided as the first argument) at runtime. Let me show you a template. There are two callbacks in this: onMatch The onMatch callback function is executed for each instance of the specified class found during the Java.choos

```javascript
Java.performNow(function() {
  Java.choose('com.ad2001.frida0x5.MainActivity', {
    onMatch: function(instance) {
      console.log("Instance found");
    },
    onComplete: function() {}
  });
});
```

**Expected:** show you a template.

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_0x5/Solution/Solution.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x5/Solution/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
