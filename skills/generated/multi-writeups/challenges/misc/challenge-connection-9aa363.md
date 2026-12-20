---
id: challenge-connection-9aa363
name: Connection
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. Adb is usually located in: Information obtained from: http://adbshell.com/
category: misc
triggers: [connection, general, unknown]
tools: [file]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-09a190c1546e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Connection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-09a190c1546e.json` (`TECH-307760985719D5A6`)
**Source validation:** `imported`

## When to use

- Connection
- general
- Unknown

## Steps

### 1. Several devices

Whenever you find several devices connected to your machine you will need to specify in which one you want to run the adb command.

```bash
adb devices
List of devices attached
{target_ip}:42135	offline
127.0.0.1:5555	device
```

### 2. Several devices (command 2)

Whenever you find several devices connected to your machine you will need to specify in which one you want to run the adb command.

```bash
adb -s 127.0.0.1:5555 shell
x86_64:/ # whoami
root
```

### 3. Port Tunneling

In case the adb port is only accessible from localhost in the android device but you have access via SSH, you can forward the port 5555 and connect via adb:

```bash
ssh -i ssh_key username@{target_ip} -L 5555:127.0.0.1:5555 -p 2222
adb connect 127.0.0.1:5555
```

### 4. adb shell pm path \

Print the path to the APK of the given .

```bash
adb shell pm path com.android.phone
```

### 5. adb shell pm clear \

Delete all data associated with a package.

```bash
adb shell pm clear com.test.abc
```

### 6. adb pull \ \[local]

Download a specified file from an emulator/device to your computer.

```bash
adb pull /sdcard/demo.mp4 ./
```

### 7. adb push \ \

Upload a specified file from your computer to an emulator/device.

```bash
adb push test.apk /sdcard
```

### 8. adb shell screencap \

Taking a screenshot of a device display.

```bash
adb shell screencap /sdcard/screen.png
```

### 9. adb shell screenrecord \[options] \

Recording the display of devices running Android 4.4 (API level 19) and higher. (press Ctrl-C to stop recording) You can download the files (images and videos) using _adb pull_

```bash
adb shell screenrecord /sdcard/demo.mp4
adb shell screenrecord --size 
adb shell screenrecord --bit-rate 
adb shell screenrecord --time-limit  #Sets the maximum recording time, in seconds. The default and maximum value is 180 (3 minutes).
adb shell screenrecord --rotate # Rotates 90 degrees
adb shell screenrecord --verbose
```

### 10. adb shell

Get a shell inside the device

```bash
adb shell
```

### 11. adb shell \

Execute a command inside the device

```bash
adb shell ls
```

### 12. pm

The following commands are executed inside of a shell

```bash
pm list packages #List installed packages
pm path  #Get the path to the apk file of tha package
am start [] #Start an activity. Whiout options you can see the help menu
am startservice [] #Start a service. Whiout options you can see the help menu
am broadcast [] #Send a broadcast. Whiout options you can see the help menu
input [text|keyevent] #Send keystrokes to device
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
