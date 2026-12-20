# Frida 0x1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6502B5CBE1D99A3E`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_0x1/Solution/Solution.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x1/Solution/Solution.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The application I will be using is the challenge APK itself. The challenge is essentially a CTF-style application, and the name of the APK is frida 0x1. Let's find its package name. Before attaching the application to Frida, let's take a moment to understand the application. Upon opening the application, we can see the interface below: The application asks us to enter a number. Let's enter a number and see. It says Try again. So let's try to decompile the application using jadx. Just by skimming through the Java code, we can understand that the application takes text input from the user, converts it into an integer, and passes that integer to a method called 'check'. Along with the input number, another integer value is passed. A random value is generated from the get_random() function when the application starts. This value falls within the range of 0 to 100 and is stored in the variabl

## Concept

The application I will be using is the challenge APK itself. The challenge is essentially a CTF-style application, and the name of the APK is frida 0x1. Let's find its package name. Before attaching the application to Frida, let's take a moment to understand the application. Upon opening the application, we can see the interface below: The application asks us to enter a number. Let's enter a number and see. It says Try again. So let's try to decompile the application using jadx. Just by skimming through the Java code, we can understand that the application takes text input from the user, converts it into an integer, and passes that integer to a method called 'check'. Along with the input number, another integer value is passed. A random value is generated from the get_random() function when the application starts. This value falls within the range of 0 to 100 and is stored in the variabl

## Objective

Reproduce the documented solution for Frida 0x1 and recover the flag.

## Prerequisites

- Basics of Reverse Engineering using jadx. Should have the capability to understand Java code. Capability to write small JavaScript snippets. Familiarity with adb. Rooted device. To set up Frida, we need to install frida-tools on our system and run the frida-server on the device. You can install Frida using pip. Next part is to copy frida server in the device. You should select the server based on  Install: pip install frida-tools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic usage Frida
- Basic usage Frida (command 2)
- Basic usage Frida (command 3)
- Challenge 0x1

## Tools

python, file, git, jadx, frida

## Phases

### analysis: Basic usage Frida

If you want to retrieve a list of packages installed on your device, you can use the following command, frida-ps: This displays the information about running processes on an Android device. U: This option is used to list processes on a USB-connected device (physical device or emulator). a: This option is used to list all processes, not just the ones owned by the current user. i: This option is used to include details about each process, such as the process ID (PID) and the name of the process. I

```bash
frida-ps -Uai
```

### analysis: Basic usage Frida (command 2)

If you want to retrieve a list of packages installed on your device, you can use the following command, frida-ps: This displays the information about running processes on an Android device. U: This option is used to list processes on a USB-connected device (physical device or emulator). a: This option is used to list all processes, not just the ones owned by the current user. i: This option is used to include details about each process, such as the process ID (PID) and the name of the process. I

```bash
frida-ps -Uai | grep ''
```

### analysis: Basic usage Frida (command 3)

If you want to retrieve a list of packages installed on your device, you can use the following command, frida-ps: This displays the information about running processes on an Android device. U: This option is used to list processes on a USB-connected device (physical device or emulator). a: This option is used to list all processes, not just the ones owned by the current user. i: This option is used to include details about each process, such as the process ID (PID) and the name of the process. I

```bash
frida -U -f
```

### analysis: Challenge 0x1

The application I will be using is the challenge APK itself. The challenge is essentially a CTF-style application, and the name of the APK is frida 0x1. Let's find its package name. Before attaching the application to Frida, let's take a moment to understand the application. Upon opening the application, we can see the interface below: The application asks us to enter a number. Let's enter a number and see. It says Try again. So let's try to decompile the application using jadx. Just by skimming

```java
public void onClick(View view) {
    String obj = editText.getText().toString();
    if (TextUtils.isDigitsOnly(obj)) {
        MainActivity.this.check(i, Integer.parseInt(obj));
    } else {
        Toast.makeText(MainActivity.this.getApplicationContext(), "Enter a valid number !!", 1).show();
    }
}
```

### analysis: Challenge 0x1 (command 2)

The application I will be using is the challenge APK itself. The challenge is essentially a CTF-style application, and the name of the APK is frida 0x1. Let's find its package name. Before attaching the application to Frida, let's take a moment to understand the application. Upon opening the application, we can see the interface below: The application asks us to enter a number. Let's enter a number and see. It says Try again. So let's try to decompile the application using jadx. Just by skimming

```java
void check(int i, int i2)
```

### analysis: Challenge 0x1 (command 3)

The application I will be using is the challenge APK itself. The challenge is essentially a CTF-style application, and the name of the APK is frida 0x1. Let's find its package name. Before attaching the application to Frida, let's take a moment to understand the application. Upon opening the application, we can see the interface below: The application asks us to enter a number. Let's enter a number and see. It says Try again. So let's try to decompile the application using jadx. Just by skimming

```java
if ((i * 2) + 4 == i2)
```

### analysis: Hooking a method

Firstly let me provide you a template , then i will explain it. Note for Frida 17+: In Frida 17, the Java bridge may need to be explicitly loaded in some contexts. If you encounter Java is not defined, add const Java = require('frida-java-bridge'); at the top of your script. Java.perform is a function in Frida used to create a special context for your script to interact with Java code in Android applications. It's like opening a door to access and manipulate the Java code running inside the app.

```javascript
Java.perform(function() {

  var  = Java.use(".");
  ..implementation = function() {

    /*
      OUR OWN IMPLEMENTATION OF THE METHOD
    */

  }

})
```

### analysis: Hooking the get_random() method

Let's try hooking the get_random() method this time. Let's write our frida script for this. First we need the package name, we already know that. Next, we need to identify the class name where the method we want to hook is located. As we can see, we should get the reference to MainActivity. Next, we will modify the script to include our custom implementation of the method. The method to hook is get_random. When we run this script, it hooks the get_random() function. This means that whenever the

```javascript
Java.perform(function() {

  var a= Java.use("com.ad2001.frida0x1.MainActivity");

})
```

**Expected:** com.ad2001.frida0x1

### analysis: Hooking the get_random() method (command 2)

Let's try hooking the get_random() method this time. Let's write our frida script for this. First we need the package name, we already know that. Next, we need to identify the class name where the method we want to hook is located. As we can see, we should get the reference to MainActivity. Next, we will modify the script to include our custom implementation of the method. The method to hook is get_random. When we run this script, it hooks the get_random() function. This means that whenever the

```java
int get_random() {
    return new Random().nextInt(100);
}
```

**Expected:** com.ad2001.frida0x1

### analysis: Hooking the get_random() method (command 3)

Let's try hooking the get_random() method this time. Let's write our frida script for this. First we need the package name, we already know that. Next, we need to identify the class name where the method we want to hook is located. As we can see, we should get the reference to MainActivity. Next, we will modify the script to include our custom implementation of the method. The method to hook is get_random. When we run this script, it hooks the get_random() function. This means that whenever the

```javascript
Java.perform(function() {

  var a= Java.use("com.ad2001.frida0x1.MainActivity");
  a.get_random.implementation = function(){

    console.log("This method is hooked");

  }

})
```

**Expected:** com.ad2001.frida0x1

### analysis: Hooking the check() method

Let's try the second method that I mentioned at the beginning. We will hook into the check() method and capture its arguments because the arguments passed to the check() method contain the random number. If we examine the arguments for the check function, the first argument, i, represents the random number, and the second one, i2, corresponds to the user-entered number. Let's capture and dump both of these arguments using Frida. When dealing with hooking methods that have arguments, it's importa

```java
...
    final int i = get_random();
...

void check(int i, int i2) {
    if ((i * 2) + 4 == i2) {

        ...
        ...
        ...

    }
}
```

**Expected:** We see that the generated random number is 16.

### analysis: Hooking the check() method (command 2)

Let's try the second method that I mentioned at the beginning. We will hook into the check() method and capture its arguments because the arguments passed to the check() method contain the random number. If we examine the arguments for the check function, the first argument, i, represents the random number, and the second one, i2, corresponds to the user-entered number. Let's capture and dump both of these arguments using Frida. When dealing with hooking methods that have arguments, it's importa

```javascript
a.check.overload(int, int).implementation = function(a, b) {

  ...

}
```

**Expected:** We see that the generated random number is 16.

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_0x1/Solution/Solution.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x1/Solution/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
