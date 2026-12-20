# Drozer Tutorial

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8C226B9CBB8B584B`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/android-app-pentesting/drozer-tutorial/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/drozer-tutorial/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Sieve (from mrwlabs) DIVA Parts of this tutorial were extracted from the Drozer documentation pdf.

## Concept

Sieve (from mrwlabs) DIVA Parts of this tutorial were extracted from the Drozer documentation pdf.

## Objective

Reproduce the documented solution for Drozer Tutorial and recover the flag.

## Prerequisites

- Install: pip install drozer-2.4.4-py2-none-any.whl; pip install twisted; pip install service_identity

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Installation
- Installation (command 2)
- Starting the Server
- Starting the Server (command 2)

## Tools

file

## Phases

### analysis: Installation

Install Drozer Client inside your host. Download it from the latest releases. Download and install drozer APK from the latest releases. At this moment it is this.

```bash
pip install drozer-2.4.4-py2-none-any.whl
pip install twisted
pip install service_identity
```

### analysis: Installation (command 2)

Install Drozer Client inside your host. Download it from the latest releases. Download and install drozer APK from the latest releases. At this moment it is this.

```bash
adb install drozer.apk
```

### analysis: Starting the Server

Agent is running on port 31415, we need to port forward to establish the communication between the Drozer Client and Agent, here is the command to do so: Finally, launch the application and press the bottom "ON" And connect to it:

```bash
adb forward tcp:31415 tcp:31415
```

### analysis: Starting the Server (command 2)

Agent is running on port 31415, we need to port forward to establish the communication between the Drozer Client and Agent, here is the command to do so: Finally, launch the application and press the bottom "ON" And connect to it:

```bash
drozer console connect
```

### analysis: Package

Find the name of the package filtering by part of the name: Basic Information of the package: Read Manifest: Attack surface of the package: Activities: Maybe you can start an activity and bypass some kind of authorization that should be prevent you from launching it. Content providers: Maybe you can access private data or exploit some vulnerability (SQL Injection or Path Traversal). Services: is debuggable: Learn more

```bash
dz> run app.package.list -f sieve
com.mwr.example.sieve
```

### analysis: Package (command 2)

Find the name of the package filtering by part of the name: Basic Information of the package: Read Manifest: Attack surface of the package: Activities: Maybe you can start an activity and bypass some kind of authorization that should be prevent you from launching it. Content providers: Maybe you can access private data or exploit some vulnerability (SQL Injection or Path Traversal). Services: is debuggable: Learn more

```bash
dz> run app.package.info -a com.mwr.example.sieve
Package: com.mwr.example.sieve
Process Name: com.mwr.example.sieve
Version: 1.0
Data Directory: /data/data/com.mwr.example.sieve
APK Path: /data/app/com.mwr.example.sieve-2.apk
UID: 10056
GID: [1028, 1015, 3003]
Shared Libraries: null
Shared User ID: null
Uses Permissions:
 - android.permission.READ_EXTERNAL_STORAGE
 - android.permission.WRITE_EXTERNAL_STORAGE
 - android.permission.INTERNET
Defines Permissions:
 - com.mwr.example.sieve.READ_KEYS
 - com.mwr.example.sieve.WRITE_KEYS
```

### analysis: Package (command 3)

Find the name of the package filtering by part of the name: Basic Information of the package: Read Manifest: Attack surface of the package: Activities: Maybe you can start an activity and bypass some kind of authorization that should be prevent you from launching it. Content providers: Maybe you can access private data or exploit some vulnerability (SQL Injection or Path Traversal). Services: is debuggable: Learn more

```bash
run app.package.manifest jakhar.aseem.diva
```

### analysis: Activities

An exported activity component’s “android:exported” value is set to “true” in the AndroidManifest.xml file: List exported activities: Start activity: Maybe you can start an activity and bypass some kind of authorization that should be prevent you from launching it. {% code overflow="wrap" %} You can also start an exported activity from adb: PackageName is com.example.demo Exported ActivityName is com.example.test.MainActivity

Documented artifact:

### analysis: Activities (command 2)

An exported activity component’s “android:exported” value is set to “true” in the AndroidManifest.xml file: List exported activities: Start activity: Maybe you can start an activity and bypass some kind of authorization that should be prevent you from launching it. {% code overflow="wrap" %} You can also start an exported activity from adb: PackageName is com.example.demo Exported ActivityName is com.example.test.MainActivity

```bash
dz> run app.activity.info -a com.mwr.example.sieve
Package: com.mwr.example.sieve
 com.mwr.example.sieve.FileSelectActivity
 com.mwr.example.sieve.MainLoginActivity
 com.mwr.example.sieve.PWList
```

### analysis: Activities (command 3)

An exported activity component’s “android:exported” value is set to “true” in the AndroidManifest.xml file: List exported activities: Start activity: Maybe you can start an activity and bypass some kind of authorization that should be prevent you from launching it. {% code overflow="wrap" %} You can also start an exported activity from adb: PackageName is com.example.demo Exported ActivityName is com.example.test.MainActivity

```bash
dz> run app.activity.start --component com.mwr.example.sieve com.mwr.example.sieve.PWList
```

### analysis: Services

A exported service is declared inside the Manifest.xml: {% code overflow="wrap" %} Inside the code check for the \*\*handleMessage\*\*function which will receive the message:

Documented artifact:

### analysis: Example

Take a look to the drozer help for app.service.send: Note that you will be sending first the data inside "_msg.what_", then "_msg.arg1_" and "_msg.arg2_", you should check inside the code which information is being used and where.\ Using the --extra option you can send something interpreted by "_msg.replyTo"_, and using --bundle-as-obj you create and object with the provided details. In the following example: what == 2354 arg1 == 9234 arg2 == 1 replyTo == object(string com.mwr.example.sieve.PIN

```bash
run app.service.send com.mwr.example.sieve com.mwr.example.sieve.AuthService --msg 2354 9234 1 --extra string com.mwr.example.sieve.PIN 1337 --bundle-as-obj
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/android-app-pentesting/drozer-tutorial/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/drozer-tutorial/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
