# Objection Tutorial

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-753106EA21864BD8`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/android-app-pentesting/frida-tutorial/objection-tutorial.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/frida-tutorial/objection-tutorial.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

objection - Runtime Mobile Exploration Objection is a runtime mobile exploration toolkit, powered by Frida. It was built with the aim of helping assess mobile applications and their security posture without the need for a jailbroken or rooted mobile device. Note: This is not some form of jailbreak / root bypass. By using objection, you are still limited by all of the restrictions imposed by the applicable sandbox you are facing.

## Concept

In a real application we should know all of the information discovered in this part before using objection thanks to static analysis. Anyway, this way maybe you can see something new as here you will only have a complete list of classes, methods and exported objects. This is also usefull if somehow you are unable to get some readable source code of the app.

## Objective

Reproduce the documented solution for Objection Tutorial and recover the flag.

## Prerequisites

- Install: pip3 install objection

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Connection
- Environment
- List activities, receivers and services
- List activities, receivers and services (command 2)

## Tools

file, frida

## Phases

### analysis: Connection

Make a regular ADB conection and start the frida server in the device (and check that frida is working in both the client and the server). If you are using a rooted device it is needed to select the application that you want to test inside the _--gadget_ option. in this case:

```bash
frida-ps -Uai
objection --gadget asvid.github.io.fridaapp explore
```

### analysis: Environment

Some interesting information (like passwords or paths) could be find inside the environment.

```bash
env
```

### analysis: List activities, receivers and services

Frida will launch an error if none is found

```bash
android hooking list activities
```

### analysis: List activities, receivers and services (command 2)

Frida will launch an error if none is found

```bash
android hooking list services
android hooking list receivers
```

### analysis: Search Classes

Lets start looking for classes inside our application

```bash
android hooking search classes asvid.github.io.fridaapp
```

### analysis: Search Methods of a class

Now lets extract the methods inside the class _MainActivity:_

```bash
android hooking search methods asvid.github.io.fridaapp MainActivity
```

### analysis: List declared Methods of a class with their parameters

Lets figure out wich parameters does the methods of the class need:

```bash
android hooking list class_methods asvid.github.io.fridaapp.MainActivity
```

### analysis: List classes

You could also list all the classes that were loaded inside the current applicatoin: This is very useful if you want to hook the method of a class and you only know the name of the class. You coul use this function to search which module owns the class and then hook its method.

```bash
android hooking list classes #List all loaded classes, As the target application gets usedmore, this command will return more classes.
```

### analysis: Hooking (watching) a method

From the source code of the application we know that the function _sum()_ from _MainActivity_ is being run every second. Lets try to dump all possible information each time the function is called (arguments, return value and backtrace):

```bash
android hooking watch class_method asvid.github.io.fridaapp.MainActivity.sum --dump-args --dump-backtrace --dump-return
```

### analysis: Hooking (watching) an entire class

Actually I find all the methods of the class MainActivity really interesting, lets hook them all. Be careful, this could crash an application. If you play with the application while the class is hooked you will see when each function is being called, its arguments and the return value.

```bash
android hooking watch class asvid.github.io.fridaapp.MainActivity --dump-args --dump-return
```

**Expected:** return value.

### analysis: Class instances

Search for and print live instances of a specific Java class, specified by a fully qualified class name. Out is the result of an attempt at getting a string value for a discovered objection which would typically contain property values for the object.

Documented artifact:
android heap print_instances

### analysis: Keystore/Intents

You can play with the keystore and intents using:

```bash
android keystore list
android intents launch_activity
android intent launch_service
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/android-app-pentesting/frida-tutorial/objection-tutorial.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/frida-tutorial/objection-tutorial.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
