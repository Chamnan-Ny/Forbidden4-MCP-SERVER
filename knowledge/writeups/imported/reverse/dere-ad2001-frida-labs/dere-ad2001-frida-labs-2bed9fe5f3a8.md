# Frida 0x6

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DDB2E5615441A4CD`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_0x6/Solution/Solution.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x6/Solution/Solution.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** Unknown
**Difficulty:** 

## Description

Let's start by installing our apk and opening it. Just like our previous challenges, there's nothing. Let's use jadx. We have already solved a similar one before. In this case, we have a get_flag() method which is not called anywhere in the application. If we call this method, it will decrypt the flag using AES and sets the flag in the Textview. If we examine the get_flag method it only takes one argument , which is an instance of the Checker class. The argument is named A, and its type is Checker. Inside the method, it checks whether A.num1 is equal to 1234 and A.num2 is equal to 4321. If the condition is true, the method proceeds to decrypt an encrypted string using AES and sets the decrypted result in a TextView . So let's examine the Checker class. In the Checker class, we have two variables. num1 num2 num1 should be equal to 1234 and num2 should be equal to 4321 to satisfy the if co

## Concept

Let's start by installing our apk and opening it. Just like our previous challenges, there's nothing. Let's use jadx. We have already solved a similar one before. In this case, we have a get_flag() method which is not called anywhere in the application. If we call this method, it will decrypt the flag using AES and sets the flag in the Textview. If we examine the get_flag method it only takes one argument , which is an instance of the Checker class. The argument is named A, and its type is Checker. Inside the method, it checks whether A.num1 is equal to 1234 and A.num2 is equal to 4321. If the condition is true, the method proceeds to decrypt an encrypted string using AES and sets the decrypted result in a TextView . So let's examine the Checker class. In the Checker class, we have two variables. num1 num2 num1 should be equal to 1234 and num2 should be equal to 4321 to satisfy the if co

## Objective

Reproduce the documented solution for Frida 0x6 and recover the flag.

## Prerequisites

- Basics of Reverse Engineering using jadx. Ability to understand Java code. Capability to write small JavaScript snippets. Familiarity with adb. Rooted device.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0x6
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

jadx, frida

## Phases

### analysis: Challenge 0x6

Let's start by installing our apk and opening it. Just like our previous challenges, there's nothing. Let's use jadx. We have already solved a similar one before. In this case, we have a get_flag() method which is not called anywhere in the application. If we call this method, it will decrypt the flag using AES and sets the flag in the Textview. If we examine the get_flag method it only takes one argument , which is an instance of the Checker class. The argument is named A, and its type is Check

```java
public void get_flag(Checker A) throws NoSuchPaddingException, NoSuchAlgorithmException, InvalidKeyException, IllegalBlockSizeException, BadPaddingException {
    // Method body
}
```

### exploitation: Solution

This is very easy to solve because we already did this in the previous post, the only difference is that the argument to the get_flag method is an object of the Checker class. I will conclude the steps to solve this below: Create a instance of the Checker class. Set num1 to1234 and num2 to 4321. Get the instance of MainActivity. Call the get_flag method using the instance as the argument. Let's start writing our frida script. First let's create the instance of the Checker class. Set the values o

```javascript
var checker = Java.use("com.ad2001.frida0x6.Checker");
var checker_obj = checker.$new(); // Class Object
```

### exploitation: Solution (command 2)

This is very easy to solve because we already did this in the previous post, the only difference is that the argument to the get_flag method is an object of the Checker class. I will conclude the steps to solve this below: Create a instance of the Checker class. Set num1 to1234 and num2 to 4321. Get the instance of MainActivity. Call the get_flag method using the instance as the argument. Let's start writing our frida script. First let's create the instance of the Checker class. Set the values o

```java
if (1234 == A.num1 && 4321 == A.num2) {
    ...
    ...
    ...
}
```

### exploitation: Solution (command 3)

This is very easy to solve because we already did this in the previous post, the only difference is that the argument to the get_flag method is an object of the Checker class. I will conclude the steps to solve this below: Create a instance of the Checker class. Set num1 to1234 and num2 to 4321. Get the instance of MainActivity. Call the get_flag method using the instance as the argument. Let's start writing our frida script. First let's create the instance of the Checker class. Set the values o

```javascript
checker_obj.num1.value = 1234;
checker_obj.num2.value = 4321;
```

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_0x6/Solution/Solution.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x6/Solution/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
