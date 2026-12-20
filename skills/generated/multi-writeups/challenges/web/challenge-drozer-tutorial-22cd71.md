---
id: challenge-drozer-tutorial-22cd71
name: Drozer Tutorial
description: Sieve (from mrwlabs) DIVA Parts of this tutorial were extracted from the Drozer documentation pdf.
category: web
triggers: [drozer tutorial, sql_injection, unknown, drozer, tutorial]
tools: [file]
artifacts: [.xml]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-000509cc3918
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Drozer Tutorial

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-000509cc3918.json` (`TECH-8C226B9CBB8B584B`)
**Source validation:** `imported`

## When to use

- Drozer Tutorial
- sql_injection
- Unknown

## Steps

### 1. Installation

Install Drozer Client inside your host. Download it from the latest releases. Download and install drozer APK from the latest releases. At this moment it is this.

```bash
pip install drozer-2.4.4-py2-none-any.whl
pip install twisted
pip install service_identity
```

### 2. Installation (command 2)

Install Drozer Client inside your host. Download it from the latest releases. Download and install drozer APK from the latest releases. At this moment it is this.

```bash
adb install drozer.apk
```

### 3. Starting the Server

Agent is running on port 31415, we need to port forward to establish the communication between the Drozer Client and Agent, here is the command to do so: Finally, launch the application and press the bottom "ON" And connect to it:

```bash
adb forward tcp:31415 tcp:31415
```

### 4. Starting the Server (command 2)

Agent is running on port 31415, we need to port forward to establish the communication between the Drozer Client and Agent, here is the command to do so: Finally, launch the application and press the bottom "ON" And connect to it:

```bash
drozer console connect
```

### 5. Package

Find the name of the package filtering by part of the name: Basic Information of the package: Read Manifest: Attack surface of the package: Activities: Maybe you can start an activity and bypass some kind of authorization that should be prevent you from launching it. Content providers: Maybe you can access private data or exploit some vulnerability (SQL Injection or Path Traversal). Services: is debuggable: Learn more

```bash
dz> run app.package.list -f sieve
com.mwr.example.sieve
```

### 6. Package (command 2)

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

### 7. Package (command 3)

Find the name of the package filtering by part of the name: Basic Information of the package: Read Manifest: Attack surface of the package: Activities: Maybe you can start an activity and bypass some kind of authorization that should be prevent you from launching it. Content providers: Maybe you can access private data or exploit some vulnerability (SQL Injection or Path Traversal). Services: is debuggable: Learn more

```bash
run app.package.manifest jakhar.aseem.diva
```

### 8. Activities

An exported activity component’s “android:exported” value is set to “true” in the AndroidManifest.xml file: List exported activities: Start activity: Maybe you can start an activity and bypass some kind of authorization that should be prevent you from launching it. {% code overflow="wrap" %} You can also start an exported activity from adb: PackageName is com.example.demo Exported ActivityName is com.example.test.MainActivity Documented artifact:

### 9. Activities (command 2)

An exported activity component’s “android:exported” value is set to “true” in the AndroidManifest.xml file: List exported activities: Start activity: Maybe you can start an activity and bypass some kind of authorization that should be prevent you from launching it. {% code overflow="wrap" %} You can also start an exported activity from adb: PackageName is com.example.demo Exported ActivityName is com.example.test.MainActivity

```bash
dz> run app.activity.info -a com.mwr.example.sieve
Package: com.mwr.example.sieve
 com.mwr.example.sieve.FileSelectActivity
 com.mwr.example.sieve.MainLoginActivity
 com.mwr.example.sieve.PWList
```

### 10. Activities (command 3)

An exported activity component’s “android:exported” value is set to “true” in the AndroidManifest.xml file: List exported activities: Start activity: Maybe you can start an activity and bypass some kind of authorization that should be prevent you from launching it. {% code overflow="wrap" %} You can also start an exported activity from adb: PackageName is com.example.demo Exported ActivityName is com.example.test.MainActivity

```bash
dz> run app.activity.start --component com.mwr.example.sieve com.mwr.example.sieve.PWList
```

### 11. Services

A exported service is declared inside the Manifest.xml: {% code overflow="wrap" %} Inside the code check for the \*\*handleMessage\*\*function which will receive the message: Documented artifact:

### 12. Example

Take a look to the drozer help for app.service.send: Note that you will be sending first the data inside "_msg.what_", then "_msg.arg1_" and "_msg.arg2_", you should check inside the code which information is being used and where.\ Using the --extra option you can send something interpreted by "_msg.replyTo"_, and using --bundle-as-obj you create and object with the provided details. In the following example: what == 2354 arg1 == 9234 arg2 == 1 replyTo == object(string com.mwr.example.sieve.PIN

```bash
run app.service.send com.mwr.example.sieve com.mwr.example.sieve.AuthService --msg 2354 9234 1 --extra string com.mwr.example.sieve.PIN 1337 --bundle-as-obj
```

## Placeholders to review

`APK`, `UID`, `GID`, `READ_EXTERNAL_STORAGE`, `WRITE_EXTERNAL_STORAGE`, `INTERNET`, `READ_KEYS`, `WRITE_KEYS`, `PIN`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
