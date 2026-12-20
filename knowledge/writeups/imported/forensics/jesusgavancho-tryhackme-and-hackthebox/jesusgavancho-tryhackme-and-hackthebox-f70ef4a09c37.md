# Sysmon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22946277F052931C`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Sysmon.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Sysmon.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Sysmon, a tool used to monitor and log events on Windows, is commonly used by enterprises as part of their monitoring and logging solutions. Part of the Windows Sysinternals package, Sysmon is similar to Windows Event Logs with further detail and granular control. This room uses a modified version of the Blue and Ice boxes, as well as Sysmon logs from the Hololive network lab. Before completing this room we recommend completing the Windows Event Log room. It is also recommended to complete the Blue and Ice rooms to get an understanding of vulnerabilities present however is not required to continue. Complete the prerequisites listed above and jump into task 2. No answer needed*

## Concept

Sysmon, a tool used to monitor and log events on Windows, is commonly used by enterprises as part of their monitoring and logging solutions. Part of the Windows Sysinternals package, Sysmon is similar to Windows Event Logs with further detail and granular control. This room uses a modified version of the Blue and Ice boxes, as well as Sysmon logs from the Hololive network lab. Before completing this room we recommend completing the Windows Event Log room. It is also recommended to complete the Blue and Ice rooms to get an understanding of vulnerabilities present however is not required to continue. Complete the prerequisites listed above and jump into task 2. No answer needed*

## Objective

Reproduce the documented solution for Sysmon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Evasion Techniques Overview
- There are a number of evasion techniques used by malware authors to both evade anti-virus and evade detections. Some examples of evasion techniques are Alternate Data Streams, Inje
- For more information about this technique check out MITRE ATT&CK T1564 and T1055.
- You can download the event logs used in this room from this task or you can open them in the Practice folder on the provided machine.
- Hunting Alternate Data Streams
- The first technique we will be looking at is hiding files using alternate data streams using Event ID 15. Event ID 15 will hash and log any NTFS Streams that are included within th
- Downloads
- Temp\7z

## Tools

nmap, file, openssl

## Phases

### analysis: Sysmon Overview

Sysmon Overview From the Microsoft Docs, "System Monitor (Sysmon) is a Windows system service and device driver that, once installed on a system, remains resident across system reboots to monitor and log system activity to the Windows event log. It provides detailed information about process creations, network connections, and changes to file creation time. By collecting the events it generates using Windows Event Collection or SIEM agents and subsequently analyzing them, you can identify malici

Documented artifact:

	
	 	C:\Windows\system32\svchost.exe -k appmodel -p -s camsvc

### analysis: Sysmon Overview (command 2)

Sysmon Overview From the Microsoft Docs, "System Monitor (Sysmon) is a Windows system service and device driver that, once installed on a system, remains resident across system reboots to monitor and log system activity to the Windows event log. It provides detailed information about process creations, network connections, and changes to file creation time. By collecting the events it generates using Windows Event Collection or SIEM agents and subsequently analyzing them, you can identify malici

Documented artifact:

	
	 	nmap.exe
	 	4444

### analysis: Sysmon Overview (command 3)

Sysmon Overview From the Microsoft Docs, "System Monitor (Sysmon) is a Windows system service and device driver that, once installed on a system, remains resident across system reboots to monitor and log system activity to the Windows event log. It provides detailed information about process creations, network connections, and changes to file creation time. By collecting the events it generates using Windows Event Collection or SIEM agents and subsequently analyzing them, you can identify malici

Documented artifact:

	
	 	\Temp\

### analysis: Installing and Preparing Sysmon

Installing Sysmon The installation for Sysmon is fairly straightforward and only requires downloading the binary from the Microsoft website. You can also download all of the Sysinternals tools with a PowerShell command if you wanted to rather than grabbing a single binary. It is also recommended to use a Sysmon config file along with Sysmon to get more detailed and high-quality event tracing. As an example config file we will be using the sysmon-config file from the SwiftOnSecurity GitHub repo.

Documented artifact:
C:\WINDOWS\system32>cd C:\Tools\Sysint

C:\Tools\Sysint>Sysmon.exe -accepteula -i sysmonconfig-export.xml

System Monitor v14.0 - System activity monitor
By Mark Russinovich and Thomas Garnier
Copyright (C) 2014-2022 Microsoft Corporation
Using libxml2. libxml2 is Copyright (C) 1998-2012 Daniel Veillard. All Rights Reserved.
Sysinternals - www.sysinternals.com

Loading configuration file with schema version 4.50
Sysmon schema version: 4.82
Configuration file validated.
Sysmon installed.
SysmonDrv installed.
Starting SysmonDrv.
SysmonDrv started.
Starting Sysmon..
Sysmon started.

C:\Tools\Sysint>

### analysis: Cutting out the Noise

Since most of the normal activity or "noise" seen on a network is excluded or filtered out with Sysmon we're able to focus on meaningful events. This allows us to quickly identify and investigate suspicious activity. When actively monitoring a network you will want to use multiple detections and techniques simultaneously in an effort to identify threats. For this room, we will only be looking at what suspicious logs will look like with both Sysmon configs and how to optimize your hunt using only

Documented artifact:
Get-WinEvent -Path  -FilterXPath '*/System/EventID=3 and */EventData/Data[@Name="DestinationPort"] and */EventData/Data=4444'

**Expected:** ┌──(kali㉿kali)-[~/Downloads]
└─$ xfreerdp /u:THM-Analyst /p:'5TgcYzF84tcBSuL1Boa%dzcvf' /v:{target_ip} /size:90%
[00:37:02:008] [174253:174254] [WARN][com.freerdp.crypto] - Certificate verification failure 'self signed certificate (18)' at stack position 0
[00:37:02:008] [174253:174254] [WARN][com.freerdp.crypto] - CN = THM-SOC-DC01.thm.soc
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - @           WARNING: CERTIFICATE NAME MISMATCH!           @
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - The hostname used for this connection ({target_ip}:3389) 
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - does not match the name given in the certificate:
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - C

### analysis: Cutting out the Noise (command 2)

Since most of the normal activity or "noise" seen on a network is excluded or filtered out with Sysmon we're able to focus on meaningful events. This allows us to quickly identify and investigate suspicious activity. When actively monitoring a network you will want to use multiple detections and techniques simultaneously in an effort to identify threats. For this room, we will only be looking at what suspicious logs will look like with both Sysmon configs and how to optimize your hunt using only

Documented artifact:
PS C:\Users\THM-Analyst> Get-WinEvent -Path C:\Users\THM-Analyst\Desktop\Scenarios\Practice\Hunting_Metasploit.evtx -FilterXPath '*/System/EventID=3 and */EventData/Data[@Name="DestinationPort"] and */EventData/Data=4444'

   ProviderName: Microsoft-Windows-Sysmon

TimeCreated                     Id LevelDisplayName Message
-----------                     -- ---------------- -------
1/5/2021 2:21:32 AM              3 Information      Network connection detected:...

**Expected:** ┌──(kali㉿kali)-[~/Downloads]
└─$ xfreerdp /u:THM-Analyst /p:'5TgcYzF84tcBSuL1Boa%dzcvf' /v:{target_ip} /size:90%
[00:37:02:008] [174253:174254] [WARN][com.freerdp.crypto] - Certificate verification failure 'self signed certificate (18)' at stack position 0
[00:37:02:008] [174253:174254] [WARN][com.freerdp.crypto] - CN = THM-SOC-DC01.thm.soc
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - @           WARNING: CERTIFICATE NAME MISMATCH!           @
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - The hostname used for this connection ({target_ip}:3389) 
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - does not match the name given in the certificate:
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - C

### analysis: Cutting out the Noise (command 3)

Since most of the normal activity or "noise" seen on a network is excluded or filtered out with Sysmon we're able to focus on meaningful events. This allows us to quickly identify and investigate suspicious activity. When actively monitoring a network you will want to use multiple detections and techniques simultaneously in an effort to identify threats. For this room, we will only be looking at what suspicious logs will look like with both Sysmon configs and how to optimize your hunt using only

Documented artifact:
PS C:\Users\THM-Analyst> Get-WinEvent -Path C:\Users\THM-Analyst\Desktop\Scenarios\Practice\Filtering.evtx -FilterXPath '*/System/EventID=3' -Oldest -MaxEvents 1 | Format-List

TimeCreated  : 1/6/2021 1:35:52 AM
ProviderName : Microsoft-Windows-Sysmon
Id           : 3
Message      : Network connection detected:
               RuleName: RDP
               UtcTime: 2021-01-06 01:35:50.464
               ProcessGuid: {6cd1ea62-b76c-5fef-1100-00000000f500}
               ProcessId: 920
               Image: C:\Windows\System32\svchost.exe
               User: NT AUTHORITY\NETWORK SERVICE
               Protocol: tcp
               Initiated: false
               SourceIsIpv6: false
               SourceIp: {target_ip}
               SourceHostname: -
               SourcePort: 20032
               SourcePortName: -
               DestinationIsIpv6: false
               DestinationIp: {target_ip}
               DestinationHostname: THM-SOC-DC01.thm.soc

**Expected:** ┌──(kali㉿kali)-[~/Downloads]
└─$ xfreerdp /u:THM-Analyst /p:'5TgcYzF84tcBSuL1Boa%dzcvf' /v:{target_ip} /size:90%
[00:37:02:008] [174253:174254] [WARN][com.freerdp.crypto] - Certificate verification failure 'self signed certificate (18)' at stack position 0
[00:37:02:008] [174253:174254] [WARN][com.freerdp.crypto] - CN = THM-SOC-DC01.thm.soc
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - @           WARNING: CERTIFICATE NAME MISMATCH!           @
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - The hostname used for this connection ({target_ip}:3389) 
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - does not match the name given in the certificate:
[00:37:02:011] [174253:174254] [ERROR][com.freerdp.crypto] - C

### analysis: Hunting Metasploit

Hunting Metasploit Metasploit is a commonly used exploit framework for penetration testing and red team operations. Metasploit can be used to easily run exploits on a machine and connect back to a meterpreter shell. We will be hunting the meterpreter shell itself and the functionality it uses. To begin hunting we will look for network connections that originate from suspicious ports such as 4444 and 5555, by default, Metasploit uses port 4444. If there is a connection to any IP known or unknown

Documented artifact:

	
		4444
		5555

### analysis: Hunting Metasploit (command 2)

Hunting Metasploit Metasploit is a commonly used exploit framework for penetration testing and red team operations. Metasploit can be used to easily run exploits on a machine and connect back to a meterpreter shell. We will be hunting the meterpreter shell itself and the functionality it uses. To begin hunting we will look for network connections that originate from suspicious ports such as 4444 and 5555, by default, Metasploit uses port 4444. If there is a connection to any IP known or unknown

Documented artifact:
Get-WinEvent -Path  -FilterXPath '*/System/EventID=3 and */EventData/Data[@Name="DestinationPort"] and */EventData/Data=4444'

### analysis: Hunting Metasploit (command 3)

Hunting Metasploit Metasploit is a commonly used exploit framework for penetration testing and red team operations. Metasploit can be used to easily run exploits on a machine and connect back to a meterpreter shell. We will be hunting the meterpreter shell itself and the functionality it uses. To begin hunting we will look for network connections that originate from suspicious ports such as 4444 and 5555, by default, Metasploit uses port 4444. If there is a connection to any IP known or unknown

Documented artifact:
PS C:\Users\THM-Analyst> Get-WinEvent -Path C:\Users\THM-Analyst\Desktop\Scenarios\Practice\Hunting_Metasploit.evtx -FilterXPath '*/System/EventID=3 and */EventData/Data[@Name="DestinationPort"] and */EventData/Data=4444'

   ProviderName: Microsoft-Windows-Sysmon

TimeCreated                     Id LevelDisplayName Message
-----------                     -- ---------------- -------
1/5/2021 2:21:32 AM              3 Information      Network connection detected:...

### analysis: Detecting Mimikatz

Detecting Mimikatz Overview Mimikatz is well known and commonly used to dump credentials from memory along with other Windows post-exploitation activity. Mimikatz is mainly known for dumping LSASS. We can hunt for the file created, execution of the file from an elevated process, creation of a remote thread, and processes that Mimikatz creates. Anti-Virus will typically pick up Mimikatz as the signature is very well known but it is still possible for threat actors to obfuscate or use droppers to

Documented artifact:

	
		mimikatz

### analysis: Detecting Mimikatz (command 2)

Detecting Mimikatz Overview Mimikatz is well known and commonly used to dump credentials from memory along with other Windows post-exploitation activity. Mimikatz is mainly known for dumping LSASS. We can hunt for the file created, execution of the file from an elevated process, creation of a remote thread, and processes that Mimikatz creates. Anti-Virus will typically pick up Mimikatz as the signature is very well known but it is still possible for threat actors to obfuscate or use droppers to

Documented artifact:

	
	       lsass.exe

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Sysmon.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Sysmon.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
