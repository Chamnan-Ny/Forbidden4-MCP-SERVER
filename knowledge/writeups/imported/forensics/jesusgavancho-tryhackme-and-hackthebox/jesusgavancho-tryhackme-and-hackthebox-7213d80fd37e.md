# Windows Forensics 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C38A4465495800E`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Windows Forensics 2.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Windows%20Forensics%202.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Introduction We learned about Windows Forensics in the previous room and practiced extracting forensic artifacts from the Windows Registry. We learned about gathering system information, user information, files and folders accessed, programs run, and external devices connected to the system, all from the Windows registry. However, the registry is not the only place where forensic artifacts are present. In this room, we will learn about forensic artifacts in other places. We will learn about the different file systems commonly used by Windows and where to look in these file systems when looking for artifacts. We will identify locations and artifacts to prove evidence of execution, file/folder

## Concept

Introduction We learned about Windows Forensics in the previous room and practiced extracting forensic artifacts from the Windows Registry. We learned about gathering system information, user information, files and folders accessed, programs run, and external devices connected to the system, all from the Windows registry. However, the registry is not the only place where forensic artifacts are present. In this room, we will learn about forensic artifacts in other places. We will learn about the different file systems commonly used by Windows and where to look in these file systems when looking for artifacts. We will identify locations and artifacts to prove evidence of execution, file/folder

## Objective

Reproduce the documented solution for Windows Forensics 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The NTFS File System
- The NTFS File System (command 2)
- The NTFS File System (command 3)
- Evidence of Execution

## Tools

file, autopsy

## Phases

### analysis: The NTFS File System

The NTFS file system As observed in the previous task, the FAT file system is a very basic file system. It does the job when it comes to organizing our data, but it offers little more in terms of security, reliability, and recovery capabilities. It also has certain limitations when it comes to file and volume sizes. Hence, Microsoft developed a newer file system called the New Technology File System (NTFS) to add these features. This file system was introduced in 1993 with the Windows NT 3.1. Ho

Documented artifact:
Administrator: Command Prompt

           
user@machine$ MFTECmd.exe

MFTECmd version {target_ip}

Author: Eric Zimmerman (saericzimmerman@gmail.com)
https://github.com/EricZimmerman/MFTECmd

        f               File to process ($MFT | $J | $LogFile | $Boot | $SDS). Required
        m               $MFT file to use when -f points to a $J file (Use this to resolve parent path in $J CSV output).

        json            Directory to save JSON formatted results to. This or --csv required unless --de or --body is specified
        jsonf           File name to save JSON formatted results to. When present, overrides default name
        csv             Directory to save CSV formatted results to. This or --json required unless --de or --body is specified
        csvf            File name to save CSV formatted results to. When present, overrides default name

        body            Directory to save bodyfile formatted results to. --bdl is also required when using th

### analysis: The NTFS File System (command 2)

The NTFS file system As observed in the previous task, the FAT file system is a very basic file system. It does the job when it comes to organizing our data, but it offers little more in terms of security, reliability, and recovery capabilities. It also has certain limitations when it comes to file and volume sizes. Hence, Microsoft developed a newer file system called the New Technology File System (NTFS) to add these features. This file system was introduced in 1993 with the Windows NT 3.1. Ho

Documented artifact:
C:\Users\THM-4n6\Desktop\EZtools>MFTECmd.exe -f C:\Users\THM-4n6\Desktop\triage\C\$MFT --csv C:\Users\THM-4n6\Desktop\THM
MFTECmd version {target_ip}

Author: Eric Zimmerman (saericzimmerman@gmail.com)
https://github.com/EricZimmerman/MFTECmd

Command line: -f C:\Users\THM-4n6\Desktop\triage\C\$MFT --csv C:\Users\THM-4n6\Desktop\THM

File type: Mft

Processed 'C:\Users\THM-4n6\Desktop\triage\C\$MFT' in 37.7607 seconds

C:\Users\THM-4n6\Desktop\triage\C\$MFT: FILE records found: 196,532 (Free records: 6,177) File size: 198MB
        CSV output will be saved to 'C:\Users\THM-4n6\Desktop\THM\20220907013817_MFTECmd_$MFT_Output.csv'

### analysis: The NTFS File System (command 3)

The NTFS file system As observed in the previous task, the FAT file system is a very basic file system. It does the job when it comes to organizing our data, but it offers little more in terms of security, reliability, and recovery capabilities. It also has certain limitations when it comes to file and volume sizes. Hence, Microsoft developed a newer file system called the New Technology File System (NTFS) to add these features. This file system was introduced in 1993 with the Windows NT 3.1. Ho

Documented artifact:
C:\Users\THM-4n6\Desktop\EZtools>MFTECmd.exe -f C:\Users\THM-4n6\Desktop\triage\C\$Boot --csv C:\Users\THM-4n6\Desktop\THM
MFTECmd version {target_ip}

Author: Eric Zimmerman (saericzimmerman@gmail.com)
https://github.com/EricZimmerman/MFTECmd

Command line: -f C:\Users\THM-4n6\Desktop\triage\C\$Boot --csv C:\Users\THM-4n6\Desktop\THM

File type: Boot

Processed 'C:\Users\THM-4n6\Desktop\triage\C\$Boot' in 0.0038 seconds

CSV output will be saved to 'C:\Users\THM-4n6\Desktop\THM\20220907015223_MFTECmd_$Boot_Output.csv'

Boot file: 'C:\Users\THM-4n6\Desktop\triage\C\$Boot'
Boot entry point: 0xEB 0x52 0x90
File system signature: NTFS

Bytes per sector: 512
Sectors per cluster: 8
Cluster size: 4,096

Total sectors: 60,668,614
Reserved sectors: 0

$MFT cluster block #: 786,432
$MFTMirr cluster block #: 2

FILE entry size: 1,024
Index entry size: 4,096

Volume serial number raw: 0xBA50A79050A75245
Volume serial number: 45 52 A7 50 90 A7 50 BA
Volume serial number 32-b

### analysis: Evidence of Execution

Now that we have learned about the File system, let's learn where to find artifacts present in the file system to perform forensic analysis. In this task, we will look into the artifacts that provide us evidence of execution: Windows Prefetch files When a program is run in Windows, it stores its information for future use. This stored information is used to load the program quickly in case of frequent use. This information is stored in prefetch files which are located in the C:\Windows\Prefetch

Documented artifact:
Administrator: Command Prompt

           
user@machine$ PECmd.exe

PECmd version {target_ip}

Author: Eric Zimmerman (saericzimmerman@gmail.com)
https://github.com/EricZimmerman/PECmd

        d               Directory to recursively process. Either this or -f is required
        f               File to process. Either this or -d is required
        k               Comma separated list of keywords to highlight in output. By default, 'temp' and 'tmp' are highlighted. Any additional keywords will be added to these.
        o               When specified, save prefetch file bytes to the given path. Useful to look at decompressed Win10 files
        q               Do not dump full details about each file processed. Speeds up processing when using --json or --csv. Default is FALSE

        json            Directory to save json representation to.
        jsonf           File name to save JSON formatted results to. When present, overrides default name
        csv

**Expected:** output: To run Prefetch Parser on a file and save the results in a CSV, we can use the following command: PECmd.

### analysis: Evidence of Execution (command 2)

Now that we have learned about the File system, let's learn where to find artifacts present in the file system to perform forensic analysis. In this task, we will look into the artifacts that provide us evidence of execution: Windows Prefetch files When a program is run in Windows, it stores its information for future use. This stored information is used to load the program quickly in case of frequent use. This information is stored in prefetch files which are located in the C:\Windows\Prefetch

Documented artifact:
Administrator: Command Prompt

           
user@machine$ WxTCmd.exe

WxTCmd version {target_ip}

Author: Eric Zimmerman (saericzimmerman@gmail.com)
https://github.com/EricZimmerman/WxTCmd

        f               File to process. Required
        csv             Directory to save CSV formatted results to. Be sure to include the full path in double quotes
        dt              The custom date/time format to use when displaying timestamps. See https://goo.gl/CNVq0k for options. Default is: yyyy-MM-dd HH:mm:ss

Examples: WxTCmd.exe -f "C:\Users\eric\AppData\Local\ConnectedDevicesPlatform\L.eric\ActivitiesCache.db" --csv c:\temp

          Database files are typically found at 'C:\Users\\AppData\Local\ConnectedDevicesPlatform\L.\ActivitiesCache.db'

          Short options (single letter) are prefixed with a single dash. Long commands are prefixed with two dashes

-f is required. Exiting

**Expected:** output: To run Prefetch Parser on a file and save the results in a CSV, we can use the following command: PECmd.

### analysis: Evidence of Execution (command 3)

Now that we have learned about the File system, let's learn where to find artifacts present in the file system to perform forensic analysis. In this task, we will look into the artifacts that provide us evidence of execution: Windows Prefetch files When a program is run in Windows, it stores its information for future use. This stored information is used to load the program quickly in case of frequent use. This information is stored in prefetch files which are located in the C:\Windows\Prefetch

Documented artifact:
Administrator: Command Prompt

           
user@machine$ JLECmd.exe

JLECmd version {target_ip}

Author: Eric Zimmerman (saericzimmerman@gmail.com)
https://github.com/EricZimmerman/JLECmd

        d               Directory to recursively process. Either this or -f is required
        f               File to process. Either this or -d is required
        q               Only show the filename being processed vs all output. Useful to speed up exporting to json and/or csv. Default is FALSE

        all             Process all files in directory vs. only files matching *.automaticDestinations-ms or *.customDestinations-ms. Default is FALSE

        csv             Directory to save CSV formatted results to. Be sure to include the full path in double quotes
        csvf            File name to save CSV formatted results to. When present, overrides default name

        html            Directory to save xhtml formatted results to. Be sure to include the full path in dou

**Expected:** output: To run Prefetch Parser on a file and save the results in a CSV, we can use the following command: PECmd.

### analysis: File/folder knowledge

Shortcut Files Windows creates a shortcut file for each file opened either locally or remotely. The shortcut files contain information about the first and last opened times of the file and the path of the opened file, along with some other data. Shortcut files can be found in the following locations: C:\Users\\AppData\Roaming\Microsoft\Windows\Recent\ C:\Users\\AppData\Roaming\Microsoft\Office\Recent\ We can use Eric Zimmerman's LECmd.exe (Lnk Explorer) to parse Shortcut files. When we run the L

Documented artifact:
Administrator: Command Prompt

           
user@machine$ LECmd.exe

LECmd version {target_ip}

Author: Eric Zimmerman (saericzimmerman@gmail.com)
https://github.com/EricZimmerman/LECmd

        d               Directory to recursively process. Either this or -f is required
        f               File to process. Either this or -d is required
        q               Only show the filename being processed vs all output. Useful to speed up exporting to json and/or csv. Default is FALSE

        r               Only process lnk files pointing to removable drives. Default is FALSE
        all             Process all files in directory vs. only files matching *.lnk. Default is FALSE

        csv             Directory to save CSV formatted results to. Be sure to include the full path in double quotes
        csvf            File name to save CSV formatted results to. When present, overrides default name

        xml             Directory to save XML formatted results t

**Expected:** we see the following options: We can use the following command to parse shortcut files using LECmd.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Windows Forensics 2.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Windows%20Forensics%202.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
