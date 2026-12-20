# macOS Gatekeeper / Quarantine / XProtect

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1FCFF3B6A4D8BD31`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-gatekeeper.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-gatekeeper.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Gatekeeper is a security feature developed for Mac operating systems, designed to ensure that users run only trusted software on their systems. It functions by validating software that a user downloads and attempts to open from sources outside the App Store, such as an app, a plug-in, or an installer package. The key mechanism of Gatekeeper lies in its verification process. It checks if the downloaded software is signed by a recognized developer, ensuring the software's authenticity. Further, it ascertains whether the software is notarised by Apple, confirming that it is devoid of known malicious content and has not been tampered with after notarisation. Additionally, Gatekeeper reinforces u

## Concept

The ACL writeextattr can be used to prevent anyone from writing an attribute in a file: Moreover, AppleDouble file format copies a file including its ACEs. In the source code it's possible to see that the ACL text representation stored inside the xattr called com.apple.acl.text is going to be set as ACL in the decompressed file. So, if you compressed an application into a zip file with AppleDouble file format with an ACL that prevents other xattrs to be written to it... the quarantine xattr wasn't set into de application: {% code overflow="wrap" %} Check the original report for more information. Note that this could also be be exploited with AppleArchives:

## Objective

Reproduce the documented solution for macOS Gatekeeper / Quarantine / XProtect and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Check Signatures
- Enumerating GateKeeper
- Enumerating GateKeeper (command 2)
- Enumerating GateKeeper (command 3)

## Tools

python, file

## Phases

### analysis: Check Signatures

When checking some malware sample you should always check the signature of the binary as the developer that signed it may be already related with malware.

```bash
# Get signer
codesign -vv -d /bin/ls 2>&1 | grep -E "Authority|TeamIdentifier"

# Check if the app’s contents have been modified
codesign --verify --verbose /Applications/Safari.app

# Get entitlements from the binary
codesign -d --entitlements :- /System/Applications/Automator.app # Check the TCC perms

# Check if the signature is valid
spctl --assess --verbose /Applications/Safari.app

# Sign a binary
codesign -s  toolsdemo
```

### enumeration: Enumerating GateKeeper

GateKeeper is both, several security components that prevent untrusted apps from being executed and also one of the components. It's possible to see the status of GateKeeper with: {% hint style="danger" %} Note that GateKeeper signature checks are performed only to files with the Quarantine attribute, not to every file. {% endhint %} GateKeeper will check if according to the preferences & the signature a binary can be executed: The database that keeps this configuration ins located in /var/db/Sy

```bash
# Check the status
spctl --status
```

**Expected:** # Open database
sqlite3 /var/db/SystemPolicy

# Get allowed rules
SELECT requirement,allow,disabled,label from authority where label != 'GKE' and disabled=0;
requirement|allow|disabled|label
anchor apple generic and certificate 1[subject.CN] = "Apple Software Update Certification Authority"|1|0|Apple Installer
anchor apple|1|0|Apple System
anchor apple generic and certificate leaf[field.1.2.840.113635.{target_ip}] exists|1|0|Mac App Store
anchor apple generic and certificate 1[field.1.2.840.113635.{target_ip}] exists and (certificate leaf[field.1.2.840.113635.{target_ip}] or certificate leaf[field.1.2.840.113635.{target_ip}]) and notarized|1|0|Notarized Developer ID
[...]

### enumeration: Enumerating GateKeeper (command 2)

GateKeeper is both, several security components that prevent untrusted apps from being executed and also one of the components. It's possible to see the status of GateKeeper with: {% hint style="danger" %} Note that GateKeeper signature checks are performed only to files with the Quarantine attribute, not to every file. {% endhint %} GateKeeper will check if according to the preferences & the signature a binary can be executed: The database that keeps this configuration ins located in /var/db/Sy

```bash
SELECT requirement,allow,disabled,label from authority where label = 'GKE' limit 5;
cdhash H"b40281d347dc574ae0850682f0fd1173aa2d0a39"|1|0|GKE
cdhash H"5fd63f5342ac0c7c0774ebcbecaf8787367c480f"|1|0|GKE
cdhash H"4317047eefac8125ce4d44cab0eb7b1dff29d19a"|1|0|GKE
cdhash H"0a71962e7a32f0c2b41ddb1fb8403f3420e1d861"|1|0|GKE
cdhash H"8d0d90ff23c3071211646c4c9c607cdb601cb18f"|1|0|GKE
```

**Expected:** # Open database
sqlite3 /var/db/SystemPolicy

# Get allowed rules
SELECT requirement,allow,disabled,label from authority where label != 'GKE' and disabled=0;
requirement|allow|disabled|label
anchor apple generic and certificate 1[subject.CN] = "Apple Software Update Certification Authority"|1|0|Apple Installer
anchor apple|1|0|Apple System
anchor apple generic and certificate leaf[field.1.2.840.113635.{target_ip}] exists|1|0|Mac App Store
anchor apple generic and certificate 1[field.1.2.840.113635.{target_ip}] exists and (certificate leaf[field.1.2.840.113635.{target_ip}] or certificate leaf[field.1.2.840.113635.{target_ip}]) and notarized|1|0|Notarized Developer ID
[...]

### enumeration: Enumerating GateKeeper (command 3)

GateKeeper is both, several security components that prevent untrusted apps from being executed and also one of the components. It's possible to see the status of GateKeeper with: {% hint style="danger" %} Note that GateKeeper signature checks are performed only to files with the Quarantine attribute, not to every file. {% endhint %} GateKeeper will check if according to the preferences & the signature a binary can be executed: The database that keeps this configuration ins located in /var/db/Sy

```bash
sudo spctl --list
```

**Expected:** # Open database
sqlite3 /var/db/SystemPolicy

# Get allowed rules
SELECT requirement,allow,disabled,label from authority where label != 'GKE' and disabled=0;
requirement|allow|disabled|label
anchor apple generic and certificate 1[subject.CN] = "Apple Software Update Certification Authority"|1|0|Apple Installer
anchor apple|1|0|Apple System
anchor apple generic and certificate leaf[field.1.2.840.113635.{target_ip}] exists|1|0|Mac App Store
anchor apple generic and certificate 1[field.1.2.840.113635.{target_ip}] exists and (certificate leaf[field.1.2.840.113635.{target_ip}] or certificate leaf[field.1.2.840.113635.{target_ip}]) and notarized|1|0|Notarized Developer ID
[...]

### analysis: Quarantine Files

Upon downloading an application or file, specific macOS applications such as web browsers or email clients attach an extended file attribute, commonly known as the "quarantine flag," to the downloaded file. This attribute acts as a security measure to mark the file as coming from an untrusted source (the internet), and potentially carrying risks. However, not all applications attach this attribute, for instance, common BitTorrent client software usually bypasses this process. The presence of a q

```bash
spctl --status
assessments enabled

spctl --enable
spctl --disable
#You can also allow nee identifies to execute code using the binary "spctl"
```

### analysis: Quarantine Files (command 2)

Upon downloading an application or file, specific macOS applications such as web browsers or email clients attach an extended file attribute, commonly known as the "quarantine flag," to the downloaded file. This attribute acts as a security measure to mark the file as coming from an untrusted source (the internet), and potentially carrying risks. However, not all applications attach this attribute, for instance, common BitTorrent client software usually bypasses this process. The presence of a q

```bash
xattr file.png
com.apple.macl
com.apple.quarantine
```

### analysis: Quarantine Files (command 3)

Upon downloading an application or file, specific macOS applications such as web browsers or email clients attach an extended file attribute, commonly known as the "quarantine flag," to the downloaded file. This attribute acts as a security measure to mark the file as coming from an untrusted source (the internet), and potentially carrying risks. However, not all applications attach this attribute, for instance, common BitTorrent client software usually bypasses this process. The presence of a q

```bash
xattr -l portada.png
com.apple.macl:
00000000  03 00 53 DA 55 1B AE 4C 4E 88 9D CA B7 5C 50 F3  |..S.U..LN.....P.|
00000010  16 94 03 00 27 63 64 97 98 FB 4F 02 84 F3 D0 DB  |....'cd...O.....|
00000020  89 53 C3 FC 03 00 27 63 64 97 98 FB 4F 02 84 F3  |.S....'cd...O...|
00000030  D0 DB 89 53 C3 FC 00 00 00 00 00 00 00 00 00 00  |...S............|
00000040  00 00 00 00 00 00 00 00                          |........|
00000048
com.apple.quarantine: 00C1;607842eb;Brave;F643CD5F-6071-46AB-83AB-390BA944DEC5
# 00c1 -- It has been allowed to eexcute this file (QTN_FLAG_USER_APPROVED = 0x0040)
# 607842eb -- Timestamp
# Brave -- App
# F643CD5F-6071-46AB-83AB-390BA944DEC5 -- UID assigned to the file downloaded
```

### analysis: XProtect

XProtect is a built-in anti-malware feature in macOS. XProtect checks any application when it's first launched or modified against its database of known malware and unsafe file types. When you download a file through certain apps, such as Safari, Mail, or Messages, XProtect automatically scans the file. If it matches any known malware in its database, XProtect will prevent the file from running and alert you to the threat. The XProtect database is updated regularly by Apple with new malware defi

```bash
system_profiler SPInstallHistoryDataType 2>/dev/null | grep -A 4 "XProtectPlistConfigData" | tail -n 5
```

### exploitation: [CVE-2022-22616](https://www.jamf.com/blog/jamf-threat-labs-safari-vuln-gatekeeper-bypass/)

In this bypass a zip file was created with an application starting to compress from application.app/Contents instead of application.app. Therefore, the quarantine attr was applied to all the files from application.app/Contents but not to application.app, which is was Gatekeeper was checking, so Gatekeeper was bypassed because when application.app was triggered it didn't have the quarantine attribute. Check the original report for more information.

```bash
zip -r test.app/Contents test.zip
```

### analysis: [CVE-2022-32910](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2022-32910)

Even if the components are different the exploitation of this vulnerability is very similar to the previous one. In this case with will generate an Apple Archive from application.app/Contents so application.app won't get the quarantine attr when decompressed by Archive Utility. Check the original report for more information.

```bash
aa archive -d test.app/Contents -o test.app.aar
```

### analysis: [CVE-2022-42821](https://www.microsoft.com/en-us/security/blog/2022/12/19/gatekeepers-achilles-heel-unearthing-a-macos-vulnerability/)

The ACL writeextattr can be used to prevent anyone from writing an attribute in a file: Moreover, AppleDouble file format copies a file including its ACEs. In the source code it's possible to see that the ACL text representation stored inside the xattr called com.apple.acl.text is going to be set as ACL in the decompressed file. So, if you compressed an application into a zip file with AppleDouble file format with an ACL that prevents other xattrs to be written to it... the quarantine xattr wasn

```bash
touch /tmp/no-attr
chmod +a "everyone deny writeextattr" /tmp/no-attr
xattr -w attrname vale /tmp/no-attr
xattr: [Errno 13] Permission denied: '/tmp/no-attr'
```

### analysis: [CVE-2022-42821](https://www.microsoft.com/en-us/security/blog/2022/12/19/gatekeepers-achilles-heel-unearthing-a-macos-vulnerability/) (command 2)

The ACL writeextattr can be used to prevent anyone from writing an attribute in a file: Moreover, AppleDouble file format copies a file including its ACEs. In the source code it's possible to see that the ACL text representation stored inside the xattr called com.apple.acl.text is going to be set as ACL in the decompressed file. So, if you compressed an application into a zip file with AppleDouble file format with an ACL that prevents other xattrs to be written to it... the quarantine xattr wasn

```bash
chmod +a "everyone deny write,writeattr,writeextattr" /tmp/test
ditto -c -k test test.zip
python3 -m http.server
# Download the zip from the browser and decompress it, the file should be without a quarantine xattr
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-gatekeeper.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-gatekeeper.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
