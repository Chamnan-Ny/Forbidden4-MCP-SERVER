---
id: challenge-avd-android-virtual-device-1889d5
name: AVD - Android Virtual Device
description: Android Studio allows to run virtual machines of Android that you can use to test APKs. In order to use them you will need: The Android SDK tools - Download here. Or Android Studio (with Android SDK tools) - Download here. In Windows (in my case) after installing Android Studio I had the SDK Tools installed in: C:\Users\\AppData\Local\Android\Sdk\tools In mac you can download the SDK tools and have them in the PATH running: Or from Android Studio GUI as indicated in https://stackoverflow.com/questions/46402772/failed-to-install-android-sdk-java-lang-noclassdeffounderror-javax-xml-bind-a which 
category: misc
triggers: [avd - android virtual device, networking, unknown, avd, android, virtual, device]
tools: [burpsuite, file, tcpdump]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-065516b8cd90
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# AVD - Android Virtual Device

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-065516b8cd90.json` (`TECH-E87675C577872FE1`)
**Source validation:** `imported`

## When to use

- AVD - Android Virtual Device
- networking
- Unknown

## Steps

### 1. What is

Android Studio allows to run virtual machines of Android that you can use to test APKs. In order to use them you will need: The Android SDK tools - Download here. Or Android Studio (with Android SDK tools) - Download here. In Windows (in my case) after installing Android Studio I had the SDK Tools installed in: C:\Users\\AppData\Local\Android\Sdk\tools In mac you can download the SDK tools and have them in the PATH running: Or from Android Studio GUI as indicated in https://stackoverflow.com/que

```bash
brew tap homebrew/cask
brew install --cask android-sdk
```

### 2. What is (command 2)

Android Studio allows to run virtual machines of Android that you can use to test APKs. In order to use them you will need: The Android SDK tools - Download here. Or Android Studio (with Android SDK tools) - Download here. In Windows (in my case) after installing Android Studio I had the SDK Tools installed in: C:\Users\\AppData\Local\Android\Sdk\tools In mac you can download the SDK tools and have them in the PATH running: Or from Android Studio GUI as indicated in https://stackoverflow.com/que

```bash
export JAVA_HOME=/Applications/Android\ Studio.app/Contents/jbr/Contents/Home
```

### 3. Command Line tool

First of all you need to decide which phone you want to use, in order to see the list of possible phones execute: Once you have decide the name of the device you want to use, you need to decide which Android image you want to run in this device.\ You can list all the options using sdkmanager: And download the one (or all) you want to use with: {% code overflow="wrap" %} Once you have downloaded the Android image you want to use you can list all the downloaded Android images with: At this moment

```bash
C:\Users\\AppData\Local\Android\Sdk\tools\bin\sdkmanager.bat --list
```

**Expected:** C:\Users\\AppData\Local\Android\Sdk\tools\bin\avdmanager.bat list device d: 0 or "automotive_1024p_landscape" Name: Automotive (1024p landscape) OEM : Google Tag : android-automotive-playstore --------- id: 1 or "Galaxy Nexus" Name: Galaxy Nexus OEM : Google --------- id: 2 or "desktop_large" Name: Large Desktop OEM : Google Tag : android-desktop --------- id: 3 or "desktop_medium" Name: Medium Desktop OEM : Google Tag : android-desktop --------- id: 4 or "Nexus 10" Name: Nexus 10 OEM : Google [

### 4. Command Line tool (command 2)

First of all you need to decide which phone you want to use, in order to see the list of possible phones execute: Once you have decide the name of the device you want to use, you need to decide which Android image you want to run in this device.\ You can list all the options using sdkmanager: And download the one (or all) you want to use with: {% code overflow="wrap" %} Once you have downloaded the Android image you want to use you can list all the downloaded Android images with: At this moment

```bash
C:\Users\\AppData\Local\Android\Sdk\tools\bin\sdkmanager.bat "platforms;android-28" "system-images;android-28;google_apis;x86_64"
```

**Expected:** C:\Users\\AppData\Local\Android\Sdk\tools\bin\avdmanager.bat list device d: 0 or "automotive_1024p_landscape" Name: Automotive (1024p landscape) OEM : Google Tag : android-automotive-playstore --------- id: 1 or "Galaxy Nexus" Name: Galaxy Nexus OEM : Google --------- id: 2 or "desktop_large" Name: Large Desktop OEM : Google Tag : android-desktop --------- id: 3 or "desktop_medium" Name: Medium Desktop OEM : Google Tag : android-desktop --------- id: 4 or "Nexus 10" Name: Nexus 10 OEM : Google [

### 5. Command Line tool (command 3)

First of all you need to decide which phone you want to use, in order to see the list of possible phones execute: Once you have decide the name of the device you want to use, you need to decide which Android image you want to run in this device.\ You can list all the options using sdkmanager: And download the one (or all) you want to use with: {% code overflow="wrap" %} Once you have downloaded the Android image you want to use you can list all the downloaded Android images with: At this moment Documented artifact: C:\Users\\AppData\Local\Android\Sdk\tools\bin\avdmanager.bat list target ---------- id: 1 or "android-28" Name: Android API 28 Type: Platform API level: 28 Revision: 6 ---------- id: 2 or "android-29" Name: Android API 29 Type: Platform API level: 29 Revision: 4

**Expected:** C:\Users\\AppData\Local\Android\Sdk\tools\bin\avdmanager.bat list device d: 0 or "automotive_1024p_landscape" Name: Automotive (1024p landscape) OEM : Google Tag : android-automotive-playstore --------- id: 1 or "Galaxy Nexus" Name: Galaxy Nexus OEM : Google --------- id: 2 or "desktop_large" Name: Large Desktop OEM : Google Tag : android-desktop --------- id: 3 or "desktop_medium" Name: Medium Desktop OEM : Google Tag : android-desktop --------- id: 4 or "Nexus 10" Name: Nexus 10 OEM : Google [

### 6. Run Virtual Machine

We have already seen how you can list the created virtual machines, but you can also list them using: You can simply run any virtual machine created using: {% code overflow="wrap" %} Or using more advance options you can run a virtual machine like: {% code overflow="wrap" %}

```bash
C:\Users\\AppData\Local\Android\Sdk\tools\emulator.exe -list-avds
AVD9
Pixel_2_API_27
```

### 7. Run Virtual Machine (command 2)

We have already seen how you can list the created virtual machines, but you can also list them using: You can simply run any virtual machine created using: {% code overflow="wrap" %} Or using more advance options you can run a virtual machine like: {% code overflow="wrap" %}

```bash
C:\Users\\AppData\Local\Android\Sdk\tools\emulator.exe -avd "VirtualMachineName"
C:\Users\\AppData\Local\Android\Sdk\tools\emulator.exe -avd "AVD9"
```

### 8. Run Virtual Machine (command 3)

We have already seen how you can list the created virtual machines, but you can also list them using: You can simply run any virtual machine created using: {% code overflow="wrap" %} Or using more advance options you can run a virtual machine like: {% code overflow="wrap" %}

```bash
C:\Users\\AppData\Local\Android\Sdk\tools\emulator.exe -avd "AVD9" -http-proxy {target_ip}:8080 -writable-system
```

### 9. Rooting a Play Store device

If you downloaded a device with Play Store you are not going to be able to get root directly, and you will get this error message Using rootAVD with Magisk I was able to root it (follow for example this video or this one).

**Expected:** $ adb root adbd cannot run as root in production builds

## Placeholders to review

`JAVA_HOME`, `AVD9`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
