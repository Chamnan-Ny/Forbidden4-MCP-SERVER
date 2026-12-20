# iOS Pentesting

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDA204493B69F182`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/ios-pentesting/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/ios-pentesting/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

When dealing with sensitive information stored in an application's memory, it is crucial to limit the exposure time of this data. There are two primary approaches to investigate memory content: creating a memory dump and analyzing the memory in real time. Both methods have their challenges, including the potential to miss critical data during the dump process or analysis.

## Concept

When dealing with sensitive information stored in an application's memory, it is crucial to limit the exposure time of this data. There are two primary approaches to investigate memory content: creating a memory dump and analyzing the memory in real time. Both methods have their challenges, including the potential to miss critical data during the dump process or analysis.

## Objective

Reproduce the documented solution for iOS Pentesting and recover the flag.

## Prerequisites

- In this page you can find information about the iOS simulator, emulators and jailbreaking: {% content-ref url="ios-testing-environment.md" %} ios-testing-environment.md {% endcontent-ref %}

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Listing Installed Apps
- IPA Structure
- IPA Structure (command 2)
- IPA Structure (command 3)

## Tools

burpsuite, socat, python, strings, file, radare2, frida

## Phases

### analysis: Listing Installed Apps

Use the command frida-ps -Uai to determine the bundle identifier of the installed apps:

```bash
frida-ps -Uai
 PID  Name                 Identifier
----  -------------------  -----------------------------------------
6847  Calendar             com.apple.mobilecal
6815  Mail                 com.apple.mobilemail
   -  App Store            com.apple.AppStore
   -  Apple Store          com.apple.store.Jolly
   -  Calculator           com.apple.calculator
   -  Camera               com.apple.camera
   -  iGoat-Swift          OWASP.iGoat-Swift
```

### analysis: IPA Structure

The structure of an IPA file is essentially that of a zipped package. By renaming its extension to .zip, it can be decompressed to reveal its contents. Within this structure, a Bundle represents a fully packaged application ready for installation. Inside, you will find a directory named .app, which encapsulates the application's resources. Info.plist: This file holds specific configuration details of the application. _CodeSignature/: This directory includes a plist file that contains a signature

```bash
plutil -convert xml1 Info.plist
```

**Expected:** reveal its contents.

### analysis: IPA Structure (command 2)

The structure of an IPA file is essentially that of a zipped package. By renaming its extension to .zip, it can be decompressed to reveal its contents. Within this structure, a Bundle represents a fully packaged application ready for installation. Inside, you will find a directory named .app, which encapsulates the application's resources. Info.plist: This file holds specific configuration details of the application. _CodeSignature/: This directory includes a plist file that contains a signature

```bash
apt install libplist-utils
plistutil -i Info.plist -o Info_xml.plist
```

**Expected:** reveal its contents.

### analysis: IPA Structure (command 3)

The structure of an IPA file is essentially that of a zipped package. By renaming its extension to .zip, it can be decompressed to reveal its contents. Within this structure, a Bundle represents a fully packaged application ready for installation. Inside, you will find a directory named .app, which encapsulates the application's resources. Info.plist: This file holds specific configuration details of the application. _CodeSignature/: This directory includes a plist file that contains a signature

```bash
grep -i  Info.plist
```

**Expected:** reveal its contents.

### analysis: Binary Reversing

Inside the .app folder you will find a binary file called . This is the file that will be executed. You can perform a basic inspection of the binary with the tool otool: Check if the app is encrypted See if there is any output for: Disassembling the binary Disassemble the text section: To print the Objective-C segment of the sample application one can use: In order to obtain a more compact Objective-C code you can use class-dump: However, the best options to disassemble the binary are: Hopper an

```bash
otool -l  | grep -A 4 LC_ENCRYPTION_INFO
```

**Expected:** otool -Vh DVIA-v2 #Check some compilation attributes
      magic  cputype cpusubtype  caps    filetype ncmds sizeofcmds      flags
MH_MAGIC_64    ARM64        ALL  0x00     EXECUTE    65       7112   NOUNDEFS DYLDLINK TWOLEVEL WEAK_DEFINES BINDS_TO_WEAK PIE

otool -L DVIA-v2 #Get third party libraries
DVIA-v2:
    /usr/lib/libc++.1.dylib (compatibility version 1.0.0, current version 400.9.1)
    /usr/lib/libsqlite3.dylib (compatibility version 9.0.0, current version 274.6.0)
    /usr/lib/libz.1.dylib (compatibility version 1.0.0, current version 1.2.11)
    @rpath/Bolts.framework/Bolts (compatibility version 1.0.0, current version 1.0.0)
[...]

### analysis: Binary Reversing (command 2)

Inside the .app folder you will find a binary file called . This is the file that will be executed. You can perform a basic inspection of the binary with the tool otool: Check if the app is encrypted See if there is any output for: Disassembling the binary Disassemble the text section: To print the Objective-C segment of the sample application one can use: In order to obtain a more compact Objective-C code you can use class-dump: However, the best options to disassemble the binary are: Hopper an

```bash
otool -tV DVIA-v2
DVIA-v2:
(__TEXT,__text) section
+[DDLog initialize]:
0000000100004ab8    sub    sp, sp, #0x60
0000000100004abc    stp    x29, x30, [sp, #0x50]   ; Latency: 6
0000000100004ac0    add    x29, sp, #0x50
0000000100004ac4    sub    x8, x29, #0x10
0000000100004ac8    mov    x9, #0x0
0000000100004acc    adrp    x10, 1098 ; 0x10044e000
0000000100004ad0    add    x10, x10, #0x268
```

**Expected:** otool -Vh DVIA-v2 #Check some compilation attributes
      magic  cputype cpusubtype  caps    filetype ncmds sizeofcmds      flags
MH_MAGIC_64    ARM64        ALL  0x00     EXECUTE    65       7112   NOUNDEFS DYLDLINK TWOLEVEL WEAK_DEFINES BINDS_TO_WEAK PIE

otool -L DVIA-v2 #Get third party libraries
DVIA-v2:
    /usr/lib/libc++.1.dylib (compatibility version 1.0.0, current version 400.9.1)
    /usr/lib/libsqlite3.dylib (compatibility version 9.0.0, current version 274.6.0)
    /usr/lib/libz.1.dylib (compatibility version 1.0.0, current version 1.2.11)
    @rpath/Bolts.framework/Bolts (compatibility version 1.0.0, current version 1.0.0)
[...]

### analysis: Binary Reversing (command 3)

Inside the .app folder you will find a binary file called . This is the file that will be executed. You can perform a basic inspection of the binary with the tool otool: Check if the app is encrypted See if there is any output for: Disassembling the binary Disassemble the text section: To print the Objective-C segment of the sample application one can use: In order to obtain a more compact Objective-C code you can use class-dump: However, the best options to disassemble the binary are: Hopper an

```bash
otool -oV DVIA-v2
DVIA-v2:
Contents of (__DATA,__objc_classlist) section
00000001003dd5b8 0x1004423d0 _OBJC_CLASS_$_DDLog
    isa        0x1004423a8 _OBJC_METACLASS_$_DDLog
    superclass 0x0 _OBJC_CLASS_$_NSObject
    cache      0x0 __objc_empty_cache
    vtable     0x0
    data       0x1003de748
        flags          0x80
        instanceStart  8
```

**Expected:** otool -Vh DVIA-v2 #Check some compilation attributes
      magic  cputype cpusubtype  caps    filetype ncmds sizeofcmds      flags
MH_MAGIC_64    ARM64        ALL  0x00     EXECUTE    65       7112   NOUNDEFS DYLDLINK TWOLEVEL WEAK_DEFINES BINDS_TO_WEAK PIE

otool -L DVIA-v2 #Get third party libraries
DVIA-v2:
    /usr/lib/libc++.1.dylib (compatibility version 1.0.0, current version 400.9.1)
    /usr/lib/libsqlite3.dylib (compatibility version 9.0.0, current version 274.6.0)
    /usr/lib/libz.1.dylib (compatibility version 1.0.0, current version 1.2.11)
    @rpath/Bolts.framework/Bolts (compatibility version 1.0.0, current version 1.0.0)
[...]

### analysis: Plist

plist files are structured XML files that contains key-value pairs. It's a way to store persistent data, so sometimes you may find sensitive information in these files. It's recommended to check these files after installing the app and after using intensively it to see if new data is written. The most common way to persist data in plist files is through the usage of NSUserDefaults. This plist file is saved inside the app sandbox in Library/Preferences/.plist The NSUserDefaults class provides a p

```bash
find ./ -name "*.plist"
```

### analysis: Plist (command 2)

plist files are structured XML files that contains key-value pairs. It's a way to store persistent data, so sometimes you may find sensitive information in these files. It's recommended to check these files after installing the app and after using intensively it to see if new data is written. The most common way to persist data in plist files is through the usage of NSUserDefaults. This plist file is saved inside the app sandbox in Library/Preferences/.plist The NSUserDefaults class provides a p

```bash
plutil -convert xml1 Info.plist
```

### analysis: Plist (command 3)

plist files are structured XML files that contains key-value pairs. It's a way to store persistent data, so sometimes you may find sensitive information in these files. It's recommended to check these files after installing the app and after using intensively it to see if new data is written. The most common way to persist data in plist files is through the usage of NSUserDefaults. This plist file is saved inside the app sandbox in Library/Preferences/.plist The NSUserDefaults class provides a p

```bash
apt install libplist-utils
plistutil -i Info.plist -o Info_xml.plist
```

### analysis: Core Data

Core Data is a framework for managing the model layer of objects in your application. Core Data can use SQLite as its persistent store, but the framework itself is not a database.\ CoreData does not encrypt it's data by default. However, an additional encryption layer can be added to CoreData. See the GitHub Repo for more details. You can find the SQLite Core Data information of an application in the path /private/var/mobile/Containers/Data/Application/{APPID}/Library/Application Support If you

Documented artifact:
-(void)storeDetails {
    AppDelegate * appDelegate = (AppDelegate *)(UIApplication.sharedApplication.delegate);

    NSManagedObjectContext *context =[appDelegate managedObjectContext];

    User *user = [self fetchUser];
    if (user) {
        return;
    }
    user = [NSEntityDescription insertNewObjectForEntityForName:@"User"
                                                  inManagedObjectContext:context];
    user.email = CoreDataEmail;
    user.password = <REDACTED_SECRET>;
    NSError *error;
    if (![context save:&error]) {
        NSLog(@"Error in saving data: %@", [error localizedDescription]);

    }else{
        NSLog(@"data stored in core data");
    }
}

### analysis: Other SQLite Databases

It's common for applications to create their own sqlite database. They may be storing sensitive data on them and leaving it unencrypted. Therefore, it's always interesting to check every database inside the applications directory. Therefore go to the application directory where the data is saved (/private/var/mobile/Containers/Data/Application/{APPID})

```bash
find ./ -name "*.sqlite" -or -name "*.db"
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/ios-pentesting/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/ios-pentesting/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
