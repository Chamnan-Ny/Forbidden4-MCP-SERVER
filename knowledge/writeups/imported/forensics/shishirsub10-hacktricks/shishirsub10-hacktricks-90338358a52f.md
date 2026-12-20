# iOS Basic Testing Operations

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D1920F899179571`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/ios-pentesting/basic-ios-testing-operations.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/ios-pentesting/basic-ios-testing-operations.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

To identify an iOS device uniquely, a 40-digit sequence known as the UDID is used. On macOS Catalina or newer, this can be found in the Finder app, as iTunes is no longer present. The device, once connected via USB and selected in Finder, reveals its UDID among other information when the details under its name are clicked through. For versions of macOS prior to Catalina, iTunes facilitates the discovery of the UDID. Detailed instructions can be found here. Command-line tools offer alternative methods for retrieving the UDID: Using I/O Registry Explorer tool ioreg: Using ideviceinstaller for macOS (and Linux): Utilizing system_profiler: Employing instruments to list devices:

## Concept

To identify an iOS device uniquely, a 40-digit sequence known as the UDID is used. On macOS Catalina or newer, this can be found in the Finder app, as iTunes is no longer present. The device, once connected via USB and selected in Finder, reveals its UDID among other information when the details under its name are clicked through. For versions of macOS prior to Catalina, iTunes facilitates the discovery of the UDID. Detailed instructions can be found here. Command-line tools offer alternative methods for retrieving the UDID: Using I/O Registry Explorer tool ioreg: Using ideviceinstaller for macOS (and Linux): Utilizing system_profiler: Employing instruments to list devices:

## Objective

Reproduce the documented solution for iOS Basic Testing Operations and recover the flag.

## Prerequisites

- Install: npm install -g itms-services; apt install zip unzip

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Identifying the UDID of an iOS Device
- Identifying the UDID of an iOS Device** (command 2)
- Identifying the UDID of an iOS Device** (command 3)
- Accessing the Device Shell

## Tools

wget, python, gdb, file, frida

## Phases

### analysis: **Identifying the UDID of an iOS Device**

To identify an iOS device uniquely, a 40-digit sequence known as the UDID is used. On macOS Catalina or newer, this can be found in the Finder app, as iTunes is no longer present. The device, once connected via USB and selected in Finder, reveals its UDID among other information when the details under its name are clicked through. For versions of macOS prior to Catalina, iTunes facilitates the discovery of the UDID. Detailed instructions can be found here. Command-line tools offer alternative me

```bash
ioreg -p IOUSB -l | grep "USB Serial"
```

**Expected:** reveals its UDID among other information when the details under its name are clicked through.

### analysis: **Identifying the UDID of an iOS Device** (command 2)

To identify an iOS device uniquely, a 40-digit sequence known as the UDID is used. On macOS Catalina or newer, this can be found in the Finder app, as iTunes is no longer present. The device, once connected via USB and selected in Finder, reveals its UDID among other information when the details under its name are clicked through. For versions of macOS prior to Catalina, iTunes facilitates the discovery of the UDID. Detailed instructions can be found here. Command-line tools offer alternative me

```bash
brew install ideviceinstaller
idevice_id -l
```

**Expected:** reveals its UDID among other information when the details under its name are clicked through.

### analysis: **Identifying the UDID of an iOS Device** (command 3)

To identify an iOS device uniquely, a 40-digit sequence known as the UDID is used. On macOS Catalina or newer, this can be found in the Finder app, as iTunes is no longer present. The device, once connected via USB and selected in Finder, reveals its UDID among other information when the details under its name are clicked through. For versions of macOS prior to Catalina, iTunes facilitates the discovery of the UDID. Detailed instructions can be found here. Command-line tools offer alternative me

```bash
system_profiler SPUSBDataType | sed -n -e '/iPad/,/Serial/p;/iPhone/,/Serial/p;/iPod/,/Serial/p' | grep "Serial Number:"
```

**Expected:** reveals its UDID among other information when the details under its name are clicked through.

### exploitation: **Accessing the Device Shell**

SSH access is enabled by installing the OpenSSH package post-jailbreak, allowing connections via ssh root@. It's crucial to change the default passwords (alpine) for users root and mobile to secure the device. SSH over USB becomes necessary in the absence of Wi-Fi, using iproxy to map device ports for SSH connections. This setup enables SSH access through USB by running: On-device shell applications, like NewTerm 2, facilitate direct device interaction, especially useful for troubleshooting. Rev

```bash
iproxy 2222 22
ssh -p 2222 root@localhost
```

### analysis: **Transferring App Data Files**

Archiving and Retrieval via SSH and SCP: It's straightforward to archive the application's Data directory using tar and then transfer it using scp. The command below archives the Data directory into a .tgz file, which is then pulled from the device:

```bash
tar czvf /tmp/data.tgz /private/var/mobile/Containers/Data/Application/8C8E7EB0-BC9B-435B-8EF8-8F5560EB0693
exit
scp -P 2222 root@localhost:/tmp/data.tgz .
```

### analysis: **Using Objection for File Management**

Interactive Shell with Objection: Launching objection provides access to the Bundle directory of an app. From here, you can navigate to the app's Documents directory and manage files, including downloading and uploading them to and from the iOS device.

```bash
objection --gadget com.apple.mobilesafari explorer
cd /var/mobile/Containers/Data/Application/72C7AAFB-1D75-4FBA-9D83-D8B4A2D44133/Documents
file download
```

### analysis: **Acquiring the IPA File**

Over-The-Air (OTA) Distribution Link: Apps distributed for testing via OTA can be downloaded using the ITMS services asset downloader tool, which is installed via npm and used to save the IPA file locally.

```bash
npm install -g itms-services
itms-services -u "itms-services://?action=download-manifest&url=https://s3-ap-southeast-1.amazonaws.com/test-uat/manifest.plist" -o - > out.ipa
```

### exploitation: **Decryption Process**

Manual Decryption Overview: iOS app binaries are encrypted by Apple using FairPlay. To reverse-engineer, one must dump the decrypted binary from memory. The decryption process involves checking for the PIE flag, adjusting memory flags, identifying the encrypted section, and then dumping and replacing this section with its decrypted form. Checking and Modifying PIE Flag: Identifying Encrypted Section and Dumping Memory: Determine the encrypted section's start and end addresses using otool and dum

```bash
otool -Vh Original_App
python change_macho_flags.py --no-pie Original_App
otool -Vh Hello_World
```

### exploitation: **Decryption Process** (command 2)

Manual Decryption Overview: iOS app binaries are encrypted by Apple using FairPlay. To reverse-engineer, one must dump the decrypted binary from memory. The decryption process involves checking for the PIE flag, adjusting memory flags, identifying the encrypted section, and then dumping and replacing this section with its decrypted form. Checking and Modifying PIE Flag: Identifying Encrypted Section and Dumping Memory: Determine the encrypted section's start and end addresses using otool and dum

```bash
otool -l Original_App | grep -A 4 LC_ENCRYPTION_INFO
dump memory dump.bin 0x8000 0x10a4000
```

### exploitation: **Decryption Process** (command 3)

Manual Decryption Overview: iOS app binaries are encrypted by Apple using FairPlay. To reverse-engineer, one must dump the decrypted binary from memory. The decryption process involves checking for the PIE flag, adjusting memory flags, identifying the encrypted section, and then dumping and replacing this section with its decrypted form. Checking and Modifying PIE Flag: Identifying Encrypted Section and Dumping Memory: Determine the encrypted section's start and end addresses using otool and dum

```bash
dd bs=1 seek= conv=notrunc if=dump.bin of=Original_App
```

### exfiltration: **frida-ios-dump**

The frida-ios-dump tool is employed for automatically decrypting and extracting apps from iOS devices. Initially, one must configure dump.py to connect to the iOS device, which can be done through localhost on port 2222 via iproxy or directly via the device's IP address and port. Applications installed on the device can be listed with the command: To dump a specific app, such as Telegram, the following command is used:

```bash
python dump.py -l
```

### exfiltration: **frida-ios-dump** (command 2)

The frida-ios-dump tool is employed for automatically decrypting and extracting apps from iOS devices. Initially, one must configure dump.py to connect to the iOS device, which can be done through localhost on port 2222 via iproxy or directly via the device's IP address and port. Applications installed on the device can be listed with the command: To dump a specific app, such as Telegram, the following command is used:

```bash
python3 dump.py -u "root" -p "" ph.telegra.Telegraph
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/ios-pentesting/basic-ios-testing-operations.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/ios-pentesting/basic-ios-testing-operations.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
