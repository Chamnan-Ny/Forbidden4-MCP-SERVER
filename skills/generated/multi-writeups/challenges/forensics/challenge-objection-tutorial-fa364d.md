---
id: challenge-objection-tutorial-fa364d
name: Objection Tutorial
description: objection - Runtime Mobile Exploration Objection is a runtime mobile exploration toolkit, powered by Frida. It was built with the aim of helping assess mobile applications and their security posture without the need for a jailbroken or rooted mobile device. Note: This is not some form of jailbreak / root bypass. By using objection, you are still limited by all of the restrictions imposed by the applicable sandbox you are facing.
category: forensics
triggers: [objection tutorial, memory_forensics, unknown, objection, tutorial]
tools: [file, frida]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-400b7cbe2bc1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Objection Tutorial

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-400b7cbe2bc1.json` (`TECH-753106EA21864BD8`)
**Source validation:** `imported`

## When to use

- Objection Tutorial
- memory_forensics
- Unknown

## Steps

### 1. Connection

Make a regular ADB conection and start the frida server in the device (and check that frida is working in both the client and the server). If you are using a rooted device it is needed to select the application that you want to test inside the _--gadget_ option. in this case:

```bash
frida-ps -Uai
objection --gadget asvid.github.io.fridaapp explore
```

### 2. Environment

Some interesting information (like passwords or paths) could be find inside the environment.

```bash
env
```

### 3. List activities, receivers and services

Frida will launch an error if none is found

```bash
android hooking list activities
```

### 4. List activities, receivers and services (command 2)

Frida will launch an error if none is found

```bash
android hooking list services
android hooking list receivers
```

### 5. Search Classes

Lets start looking for classes inside our application

```bash
android hooking search classes asvid.github.io.fridaapp
```

### 6. Search Methods of a class

Now lets extract the methods inside the class _MainActivity:_

```bash
android hooking search methods asvid.github.io.fridaapp MainActivity
```

### 7. List declared Methods of a class with their parameters

Lets figure out wich parameters does the methods of the class need:

```bash
android hooking list class_methods asvid.github.io.fridaapp.MainActivity
```

### 8. List classes

You could also list all the classes that were loaded inside the current applicatoin: This is very useful if you want to hook the method of a class and you only know the name of the class. You coul use this function to search which module owns the class and then hook its method.

```bash
android hooking list classes #List all loaded classes, As the target application gets usedmore, this command will return more classes.
```

### 9. Hooking (watching) a method

From the source code of the application we know that the function _sum()_ from _MainActivity_ is being run every second. Lets try to dump all possible information each time the function is called (arguments, return value and backtrace):

```bash
android hooking watch class_method asvid.github.io.fridaapp.MainActivity.sum --dump-args --dump-backtrace --dump-return
```

### 10. Hooking (watching) an entire class

Actually I find all the methods of the class MainActivity really interesting, lets hook them all. Be careful, this could crash an application. If you play with the application while the class is hooked you will see when each function is being called, its arguments and the return value.

```bash
android hooking watch class asvid.github.io.fridaapp.MainActivity --dump-args --dump-return
```

**Expected:** return value.

### 11. Class instances

Search for and print live instances of a specific Java class, specified by a fully qualified class name. Out is the result of an attempt at getting a string value for a discovered objection which would typically contain property values for the object. Documented artifact: android heap print_instances

### 12. Keystore/Intents

You can play with the keystore and intents using:

```bash
android keystore list
android intents launch_activity
android intent launch_service
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
