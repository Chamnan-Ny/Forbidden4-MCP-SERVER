---
id: challenge-windows-forensics-2-298cb0
name: Windows Forensics 2
description: Introduction We learned about Windows Forensics in the previous room and practiced extracting forensic artifacts from the Windows Registry. We learned about gathering system information, user information, files and folders accessed, programs run, and external devices connected to the system, all from the Windows registry. However, the registry is not the only place where forensic artifacts are present. In this room, we will learn about forensic artifacts in other places. We will learn about the different file systems commonly used by Windows and where to look in these file systems when looking
category: forensics
triggers: [windows forensics 2, disk_forensics, unknown, windows, forensics]
tools: [file, autopsy]
artifacts: [.csv, .db]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-7213d80fd37e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Windows Forensics 2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-7213d80fd37e.json` (`TECH-0C38A4465495800E`)
**Source validation:** `imported`

## When to use

- Windows Forensics 2
- disk_forensics
- Unknown

## Steps

### 1. The NTFS File System

The NTFS file system As observed in the previous task, the FAT file system is a very basic file system. It does the job when it comes to organizing our data, but it offers little more in terms of security, reliability, and recovery capabilities. It also has certain limitations when it comes to file and volume sizes. Hence, Microsoft developed a newer file system called the New Technology File System (NTFS) to add these features. This file system was introduced in 1993 with the Windows NT 3.1. Ho Documented artifact: Administrator: Command Prompt user@machine$ MFTECmd.exe MFTECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/MFTECmd f File to process ($MFT | $J | $LogFile | $Boot | $SDS). Required m $MFT file to use when -f points to a $J file (Use this to resolve parent path in $J CSV output). json Directory to save JSON formatted results to. This or --csv required unless --de or --body is specified jsonf File name to save JSON 

### 2. The NTFS File System (command 2)

The NTFS file system As observed in the previous task, the FAT file system is a very basic file system. It does the job when it comes to organizing our data, but it offers little more in terms of security, reliability, and recovery capabilities. It also has certain limitations when it comes to file and volume sizes. Hence, Microsoft developed a newer file system called the New Technology File System (NTFS) to add these features. This file system was introduced in 1993 with the Windows NT 3.1. Ho Documented artifact: C:\Users\THM-4n6\Desktop\EZtools>MFTECmd.exe -f C:\Users\THM-4n6\Desktop\triage\C\$MFT --csv C:\Users\THM-4n6\Desktop\THM MFTECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/MFTECmd Command line: -f C:\Users\THM-4n6\Desktop\triage\C\$MFT --csv C:\Users\THM-4n6\Desktop\THM File type: Mft Processed 'C:\Users\THM-4n6\Desktop\triage\C\$MFT' in 37.7607 seconds C:\Users\THM-4n6\Desktop\triage\C\$MFT: FILE records found: 

### 3. The NTFS File System (command 3)

The NTFS file system As observed in the previous task, the FAT file system is a very basic file system. It does the job when it comes to organizing our data, but it offers little more in terms of security, reliability, and recovery capabilities. It also has certain limitations when it comes to file and volume sizes. Hence, Microsoft developed a newer file system called the New Technology File System (NTFS) to add these features. This file system was introduced in 1993 with the Windows NT 3.1. Ho Documented artifact: C:\Users\THM-4n6\Desktop\EZtools>MFTECmd.exe -f C:\Users\THM-4n6\Desktop\triage\C\$Boot --csv C:\Users\THM-4n6\Desktop\THM MFTECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/MFTECmd Command line: -f C:\Users\THM-4n6\Desktop\triage\C\$Boot --csv C:\Users\THM-4n6\Desktop\THM File type: Boot Processed 'C:\Users\THM-4n6\Desktop\triage\C\$Boot' in 0.0038 seconds CSV output will be saved to 'C:\Users\THM-4n6\Desktop\THM

### 4. Evidence of Execution

Now that we have learned about the File system, let's learn where to find artifacts present in the file system to perform forensic analysis. In this task, we will look into the artifacts that provide us evidence of execution: Windows Prefetch files When a program is run in Windows, it stores its information for future use. This stored information is used to load the program quickly in case of frequent use. This information is stored in prefetch files which are located in the C:\Windows\Prefetch Documented artifact: Administrator: Command Prompt user@machine$ PECmd.exe PECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/PECmd d Directory to recursively process. Either this or -f is required f File to process. Either this or -d is required k Comma separated list of keywords to highlight in output. By default, 'temp' and 'tmp' are highlighted. Any additional keywords will be added to these. o When specified, save prefetch file byte

**Expected:** output: To run Prefetch Parser on a file and save the results in a CSV, we can use the following command: PECmd.

### 5. Evidence of Execution (command 2)

Now that we have learned about the File system, let's learn where to find artifacts present in the file system to perform forensic analysis. In this task, we will look into the artifacts that provide us evidence of execution: Windows Prefetch files When a program is run in Windows, it stores its information for future use. This stored information is used to load the program quickly in case of frequent use. This information is stored in prefetch files which are located in the C:\Windows\Prefetch Documented artifact: Administrator: Command Prompt user@machine$ WxTCmd.exe WxTCmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/WxTCmd f File to process. Required csv Directory to save CSV formatted results to. Be sure to include the full path in double quotes dt The custom date/time format to use when displaying timestamps. See https://goo.gl/CNVq0k for options. Default is: yyyy-MM-dd HH:mm:ss Examples: WxTCmd.exe -f "C:\Users\eric\AppD

**Expected:** output: To run Prefetch Parser on a file and save the results in a CSV, we can use the following command: PECmd.

### 6. Evidence of Execution (command 3)

Now that we have learned about the File system, let's learn where to find artifacts present in the file system to perform forensic analysis. In this task, we will look into the artifacts that provide us evidence of execution: Windows Prefetch files When a program is run in Windows, it stores its information for future use. This stored information is used to load the program quickly in case of frequent use. This information is stored in prefetch files which are located in the C:\Windows\Prefetch Documented artifact: Administrator: Command Prompt user@machine$ JLECmd.exe JLECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/JLECmd d Directory to recursively process. Either this or -f is required f File to process. Either this or -d is required q Only show the filename being processed vs all output. Useful to speed up exporting to json and/or csv. Default is FALSE all Process all files in directory vs. only files matching *.automati

**Expected:** output: To run Prefetch Parser on a file and save the results in a CSV, we can use the following command: PECmd.

### 7. File/folder knowledge

Shortcut Files Windows creates a shortcut file for each file opened either locally or remotely. The shortcut files contain information about the first and last opened times of the file and the path of the opened file, along with some other data. Shortcut files can be found in the following locations: C:\Users\\AppData\Roaming\Microsoft\Windows\Recent\ C:\Users\\AppData\Roaming\Microsoft\Office\Recent\ We can use Eric Zimmerman's LECmd.exe (Lnk Explorer) to parse Shortcut files. When we run the L Documented artifact: Administrator: Command Prompt user@machine$ LECmd.exe LECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/LECmd d Directory to recursively process. Either this or -f is required f File to process. Either this or -d is required q Only show the filename being processed vs all output. Useful to speed up exporting to json and/or csv. Default is FALSE r Only process lnk files pointing to removable drives. Default is FALSE

**Expected:** we see the following options: We can use the following command to parse shortcut files using LECmd.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
