# Connection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-307760985719D5A6`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/android-app-pentesting/adb-commands.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/adb-commands.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. Adb is usually located in: Information obtained from: http://adbshell.com/

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. Adb is usually located in: Information obtained from: http://adbshell.com/

## Objective

Reproduce the documented solution for Connection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Several devices
- Several devices (command 2)
- Port Tunneling
- adb shell pm path \

## Tools

file

## Phases

### analysis: Several devices

Whenever you find several devices connected to your machine you will need to specify in which one you want to run the adb command.

```bash
adb devices
List of devices attached
{target_ip}:42135	offline
127.0.0.1:5555	device
```

### analysis: Several devices (command 2)

Whenever you find several devices connected to your machine you will need to specify in which one you want to run the adb command.

```bash
adb -s 127.0.0.1:5555 shell
x86_64:/ # whoami
root
```

### analysis: Port Tunneling

In case the adb port is only accessible from localhost in the android device but you have access via SSH, you can forward the port 5555 and connect via adb:

```bash
ssh -i ssh_key username@{target_ip} -L 5555:127.0.0.1:5555 -p 2222
adb connect 127.0.0.1:5555
```

### exploitation: adb shell pm path \

Print the path to the APK of the given .

```bash
adb shell pm path com.android.phone
```

### exploitation: adb shell pm clear \

Delete all data associated with a package.

```bash
adb shell pm clear com.test.abc
```

### analysis: adb pull \ \[local]

Download a specified file from an emulator/device to your computer.

```bash
adb pull /sdcard/demo.mp4 ./
```

### analysis: adb push \ \

Upload a specified file from your computer to an emulator/device.

```bash
adb push test.apk /sdcard
```

### exploitation: adb shell screencap \

Taking a screenshot of a device display.

```bash
adb shell screencap /sdcard/screen.png
```

### exploitation: adb shell screenrecord \[options] \

Recording the display of devices running Android 4.4 (API level 19) and higher. (press Ctrl-C to stop recording) You can download the files (images and videos) using _adb pull_

```bash
adb shell screenrecord /sdcard/demo.mp4
adb shell screenrecord --size 
adb shell screenrecord --bit-rate 
adb shell screenrecord --time-limit  #Sets the maximum recording time, in seconds. The default and maximum value is 180 (3 minutes).
adb shell screenrecord --rotate # Rotates 90 degrees
adb shell screenrecord --verbose
```

### exploitation: adb shell

Get a shell inside the device

```bash
adb shell
```

### exploitation: adb shell \

Execute a command inside the device

```bash
adb shell ls
```

### analysis: pm

The following commands are executed inside of a shell

```bash
pm list packages #List installed packages
pm path  #Get the path to the apk file of tha package
am start [] #Start an activity. Whiout options you can see the help menu
am startservice [] #Start a service. Whiout options you can see the help menu
am broadcast [] #Send a broadcast. Whiout options you can see the help menu
input [text|keyevent] #Send keystrokes to device
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/android-app-pentesting/adb-commands.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/adb-commands.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
