# Windows Artifacts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D75D5499D4D93022`
> Repository: shishirsub10/hacktricks
> Original path: generic-methodologies-and-resources/basic-forensic-methodology/windows-forensics/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/basic-forensic-methodology/windows-forensics/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

You can extract them from C:\Windows\Tasks or C:\Windows\System32\Tasks and read them as XML.

## Concept

You can extract them from C:\Windows\Tasks or C:\Windows\System32\Tasks and read them as XML.

## Objective

Reproduce the documented solution for Windows Artifacts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recycle Bin
- Recent Documents (LNK)
- Windows Prefetch
- SRUM

## Tools

file

## Phases

### analysis: Recycle Bin

In Vista/Win7/Win8/Win10 the Recycle Bin can be found in the folder $Recycle.bin in the root of the drive (C:\$Recycle.bin).\ When a file is deleted in this folder 2 specific files are created: $I{id}: File information (date of when it was deleted} $R{id}: Content of the file Having these files you can use the tool Rifiuti to get the original address of the deleted files and the date it was deleted (use rifiuti-vista.exe for Vista – Win10).

**Expected:** .\rifiuti-vista.exe C:\Users\student\Desktop\Recycle

### analysis: Recent Documents (LNK)

Windows automatically creates these shortcuts when the user open, uses or creates a file in: Win7-Win10: C:\Users\\AppData\Roaming\Microsoft\Windows\Recent\ Office: C:\Users\\AppData\Roaming\Microsoft\Office\Recent\ When a folder is created, a link to the folder, to the parent folder, and the grandparent folder is also created. These automatically created link files contain information about the origin like if it's a file or a folder, MAC times of that file, volume information of where is the fi

**Expected:** LECmd.exe -d C:\Users\student\Desktop\LNKs --csv C:\Users\student\Desktop\LNKs

### analysis: Windows Prefetch

Prefetching is a technique that allows a computer to silently fetch the necessary resources needed to display content that a user might access in the near future so resources can be accessed quicker. Windows prefetch consists of creating caches of the executed programs to be able to load them faster. These caches as created as .pf files inside the path: C:\Windows\Prefetch. There is a limit of 128 files in XP/VISTA/WIN7 and 1024 files in Win8/Win10. The file name is created as {program_name}-{ha

```bash
.\PECmd.exe -d C:\Users\student\Desktop\Prefetch --html "C:\Users\student\Desktop\out_folder"
```

### analysis: SRUM

System Resource Usage Monitor (SRUM) monitors the resources consumed by a process. It appeared in W8 and it stores the data in an ESE database located in C:\Windows\System32\sru\SRUDB.dat. It gives the following information: AppID and Path User that executed the process Sent Bytes Received Bytes Network Interface Connection duration Process duration This information is updated every 60 mins. You can obtain the date from this file using the tool srum\_dump.

```bash
.\srum_dump.exe -i C:\Users\student\Desktop\SRUDB.dat -t SRUM_TEMPLATE.xlsx -o C:\Users\student\Desktop\srum
```

### analysis: Amcache

The Amcache.hve file is essentially a registry hive that logs details about applications that have been executed on a system. It is typically found at C:\Windows\AppCompat\Programas\Amcache.hve. This file is notable for storing records of recently executed processes, including the paths to the executable files and their SHA1 hashes. This information is invaluable for tracking the activity of applications on a system. To extract and analyze the data from Amcache.hve, the AmcacheParser tool can be

```bash
AmcacheParser.exe -f C:\Users\genericUser\Desktop\Amcache.hve --csv C:\Users\genericUser\Desktop\outputFolder
```

**Expected:** output the results in CSV format: Among the generated CSV files, the Amcache_Unassociated file entries is particularly noteworthy due to the rich information it provides about unassociated file entries.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `generic-methodologies-and-resources/basic-forensic-methodology/windows-forensics/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/basic-forensic-methodology/windows-forensics/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
