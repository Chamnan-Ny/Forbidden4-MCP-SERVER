# Frida 0x2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-006278E4D45AA339`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_0x2/Solution/Solution.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x2/Solution/Solution.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** Unknown
**Difficulty:** 

## Description

Let's start with our apk. So let's install the application and take a look. The application is quite simple,it only consists of a TextView, without any buttons or additional elements. The text displayed in the TextView reads 'HOOK ME!'. Well, that's precisely what we're going to do. Let's use jadx to reverse engineer the application. As we can see, it's a very small application. The only thing the application is currently doing is setting up the TextView. It's evident that our flag is within the get_flag() method. However, the method is not being called from anywhere. The get_flag() method is responsible for decrypting the flag and setting it into the TextView. From our initial observation, it's clear that AES is being used. While there are other methods to easily obtain the flag, that's not the primary goal here. There is also an if condition that checks if the argument variable a equal

## Concept

Let's start with our apk. So let's install the application and take a look. The application is quite simple,it only consists of a TextView, without any buttons or additional elements. The text displayed in the TextView reads 'HOOK ME!'. Well, that's precisely what we're going to do. Let's use jadx to reverse engineer the application. As we can see, it's a very small application. The only thing the application is currently doing is setting up the TextView. It's evident that our flag is within the get_flag() method. However, the method is not being called from anywhere. The get_flag() method is responsible for decrypting the flag and setting it into the TextView. From our initial observation, it's clear that AES is being used. While there are other methods to easily obtain the flag, that's not the primary goal here. There is also an if condition that checks if the argument variable a equal

## Objective

Reproduce the documented solution for Frida 0x2 and recover the flag.

## Prerequisites

- Basics of Reverse Engineering using jadx. Ability to read and understand Java code. Capability to write small JavaScript snippets. Familiarity with adb. Rooted device.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0x2
- Challenge 0x2 (command 2)
- Challenge 0x2 (command 3)

## Tools

jadx, frida

## Phases

### analysis: Challenge 0x2

Let's start with our apk. So let's install the application and take a look. The application is quite simple,it only consists of a TextView, without any buttons or additional elements. The text displayed in the TextView reads 'HOOK ME!'. Well, that's precisely what we're going to do. Let's use jadx to reverse engineer the application. As we can see, it's a very small application. The only thing the application is currently doing is setting up the TextView. It's evident that our flag is within the

```javascript
Java.perform(function() {

    var  = Java.use(".");
    .();

})
```

### analysis: Challenge 0x2 (command 2)

Let's start with our apk. So let's install the application and take a look. The application is quite simple,it only consists of a TextView, without any buttons or additional elements. The text displayed in the TextView reads 'HOOK ME!'. Well, that's precisely what we're going to do. Let's use jadx to reverse engineer the application. As we can see, it's a very small application. The only thing the application is currently doing is setting up the TextView. It's evident that our flag is within the

```javascript
Java.perform(function() {

    var a = Java.use("com.ad2001.frida0x2.MainActivity");

})
```

### analysis: Challenge 0x2 (command 3)

Let's start with our apk. So let's install the application and take a look. The application is quite simple,it only consists of a TextView, without any buttons or additional elements. The text displayed in the TextView reads 'HOOK ME!'. Well, that's precisely what we're going to do. Let's use jadx to reverse engineer the application. As we can see, it's a very small application. The only thing the application is currently doing is setting up the TextView. It's evident that our flag is within the

```javascript
Java.perform(function() {

    var a = Java.use("com.ad2001.frida0x2.MainActivity");
    a.get_flag(4919);  // method name

})
```

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_0x2/Solution/Solution.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x2/Solution/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
