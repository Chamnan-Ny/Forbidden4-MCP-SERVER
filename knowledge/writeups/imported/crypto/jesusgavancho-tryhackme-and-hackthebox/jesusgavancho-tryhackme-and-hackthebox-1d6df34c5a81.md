# Windows Privilege Escalation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4526D2A693F2E875`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Windows Privilege Escalation.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Windows%20Privilege%20Escalation.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

During a penetration test, you will often have access to some Windows hosts with an unprivileged user. Unprivileged users will hold limited access, including their files and folders only, and have no means to perform administrative tasks on the host, preventing you from having complete control over your target. This room covers fundamental techniques that attackers can use to elevate privileges in a Windows environment, allowing you to use any initial unprivileged foothold on a host to escalate to an administrator account, where possible. If you want to brush up on your skills first, you can have a look through the Windows Fundamentals Module or the Hacking Windows Module. Click and continue

## Concept

During a penetration test, you will often have access to some Windows hosts with an unprivileged user. Unprivileged users will hold limited access, including their files and folders only, and have no means to perform administrative tasks on the host, preventing you from having complete control over your target. This room covers fundamental techniques that attackers can use to elevate privileges in a Windows environment, allowing you to use any initial unprivileged foothold on a host to escalate to an administrator account, where possible. If you want to brush up on your skills first, you can have a look through the Windows Fundamentals Module or the Hacking Windows Module. Click and continue

## Objective

Reproduce the documented solution for Windows Privilege Escalation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Harvesting Passwords from Usual Spots
- Harvesting Passwords from Usual Spots (command 2)
- Harvesting Passwords from Usual Spots (command 3)
- use pwnd with the pass SimplePass123 (just choose pwnd and enter)

## Tools

wget, netcat, python, strings, file, impacket, responder, sonic-visualiser

## Phases

### analysis: Harvesting Passwords from Usual Spots

The easiest way to gain access to another user is to gather credentials from a compromised machine. Such credentials could exist for many reasons, including a careless user leaving them around in plaintext files; or even stored by some software like browsers or email clients. This task will present some known places to look for passwords on a Windows system. Before going into the task, remember to click the Start Machine button. You will be using the same machine throughout tasks 3 to 5. If you

Documented artifact:

    Administrator
    thm.local
    MyPassword123

**Expected:** Note: The command above will only work from cmd.exe, as Powershell won't recognize %userprofile% as an environment variable. To read the file from Powershell, you'd have to replace `%userprofile%` with `$Env:userprofile`.
...
Saved Windows Credentials

Windows allows us to use other users' credentials. This function also gives the option to save these credentials on the system. The command below will list saved credentials:
...
While you can't see the actual passwords, if you notice any credentials worth trying, you can use them with the runas command and the /savecred option, as seen below.
...
Note: Simon Tatham is the creator of PuTTY (and his name is part of the path), not the username for which we are retrieving the password. The stored proxy username should also be visible after running the command above.

Just as putty stores credentials, any software that stores passwords, including browsers, email clients, FTP clients, SSH clients, VNC software and others, will have methods to recover any passwords the user has saved.
...
A password for the julia.jones user has been left on the Powershell history. What is the password?
*ZuperCkretPa5z *
...
A web server is running on the r

### analysis: Harvesting Passwords from Usual Spots (command 2)

The easiest way to gain access to another user is to gather credentials from a compromised machine. Such credentials could exist for many reasons, including a careless user leaving them around in plaintext files; or even stored by some software like browsers or email clients. This task will present some known places to look for passwords on a Windows system. Before going into the task, remember to click the Start Machine button. You will be using the same machine throughout tasks 3 to 5. If you

Documented artifact:
IIS Configuration

Internet Information Services (IIS) is the default web server on Windows installations. The configuration of websites on IIS is stored in a file called web.config and can store passwords for databases or configured authentication mechanisms. Depending on the installed version of IIS, we can find web.config in one of the following locations:

    C:\inetpub\wwwroot\web.config
    C:\Windows\Microsoft.NET\Framework64\v4.0.30319\Config\web.config

Here is a quick way to find database connection strings on the file:

**Expected:** Note: The command above will only work from cmd.exe, as Powershell won't recognize %userprofile% as an environment variable. To read the file from Powershell, you'd have to replace `%userprofile%` with `$Env:userprofile`.
...
Saved Windows Credentials

Windows allows us to use other users' credentials. This function also gives the option to save these credentials on the system. The command below will list saved credentials:
...
While you can't see the actual passwords, if you notice any credentials worth trying, you can use them with the runas command and the /savecred option, as seen below.
...
Note: Simon Tatham is the creator of PuTTY (and his name is part of the path), not the username for which we are retrieving the password. The stored proxy username should also be visible after running the command above.

Just as putty stores credentials, any software that stores passwords, including browsers, email clients, FTP clients, SSH clients, VNC software and others, will have methods to recover any passwords the user has saved.
...
A password for the julia.jones user has been left on the Powershell history. What is the password?
*ZuperCkretPa5z *
...
A web server is running on the r

### analysis: Harvesting Passwords from Usual Spots (command 3)

The easiest way to gain access to another user is to gather credentials from a compromised machine. Such credentials could exist for many reasons, including a careless user leaving them around in plaintext files; or even stored by some software like browsers or email clients. This task will present some known places to look for passwords on a Windows system. Before going into the task, remember to click the Start Machine button. You will be using the same machine throughout tasks 3 to 5. If you

Documented artifact:
Retrieve Credentials from Software: PuTTY

PuTTY is an SSH client commonly found on Windows systems. Instead of having to specify a connection's parameters every single time, users can store sessions where the IP, user and other configurations can be stored for later use. While PuTTY won't allow users to store their SSH password, it will store proxy configurations that include cleartext authentication credentials.

To retrieve the stored proxy credentials, you can search under the following registry key for ProxyPassword with the following command:

**Expected:** Note: The command above will only work from cmd.exe, as Powershell won't recognize %userprofile% as an environment variable. To read the file from Powershell, you'd have to replace `%userprofile%` with `$Env:userprofile`.
...
Saved Windows Credentials

Windows allows us to use other users' credentials. This function also gives the option to save these credentials on the system. The command below will list saved credentials:
...
While you can't see the actual passwords, if you notice any credentials worth trying, you can use them with the runas command and the /savecred option, as seen below.
...
Note: Simon Tatham is the creator of PuTTY (and his name is part of the path), not the username for which we are retrieving the password. The stored proxy username should also be visible after running the command above.

Just as putty stores credentials, any software that stores passwords, including browsers, email clients, FTP clients, SSH clients, VNC software and others, will have methods to recover any passwords the user has saved.
...
A password for the julia.jones user has been left on the Powershell history. What is the password?
*ZuperCkretPa5z *
...
A web server is running on the r

### analysis: use pwnd with the pass SimplePass123 (just choose pwnd and enter)

C:\Windows\system32>whoami wprivesc3\pwnd C:\Windows\system32>type C:\Users\Administrator\Desktop\flag.txt <REDACTED_FLAG> PS C:\> Set-ExecutionPolicy Bypass -Scope process -Force PS C:\> . .\PrivescCheck.ps1 PS C:\> Invoke-PrivescCheck user@kali$ wes.py systeminfo.txt

Documented artifact:
![[Pasted image 20220902121217.png]]

Get the flag on the Administrator's desktop.
*<REDACTED_FLAG> *

###  Tools of the Trade 

Several scripts exist to conduct system enumeration in ways similar to the ones seen in the previous task. These tools can shorten the enumeration process time and uncover different potential privilege escalation vectors. However, please remember that automated tools can sometimes miss privilege escalation.

Below are a few tools commonly used to identify privilege escalation vectors. Feel free to run them against any of the machines in this room and see if the results match the discussed attack vectors.

WinPEAS

WinPEAS is a script developed to enumerate the target system to uncover privilege escalation paths. You can find more information about winPEAS and download either the precompiled executable or a .bat script. WinPEAS will run commands similar to the ones listed in the previous task and print their output. The output from winPEAS can be lengthy and sometimes difficult to read. This is why it would be good practice to always redirect the output to a file, as shown below:

**Expected:** Metasploit

If you already have a Meterpreter shell on the target system, you can use the `multi/recon/local_exploit_suggester` module to list vulnerabilities that may affect the target system and allow you to elevate your privileges on the target system.

Click and continue learning!
*No answer needed*

### Conclusion 

In this room, we have introduced several privilege escalation techniques available in Windows systems. These techniques should provide you with a solid background on the most common paths attackers can take to elevate privileges on a system. Should you be interested in learning about additional techniques, the following resources are available:

    PayloadsAllTheThings - Windows Privilege Escalation (https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/Methodology%20and%20Resources/Windows%20-%20Privilege%20Escalation.md)
    Priv2Admin - Abusing Windows Privileges (https://github.com/gtworek/Priv2Admin)
    RogueWinRM Exploit (https://github.com/antonioC

### analysis: use pwnd with the pass SimplePass123 (just choose pwnd and enter) (command 2)

C:\Windows\system32>whoami wprivesc3\pwnd C:\Windows\system32>type C:\Users\Administrator\Desktop\flag.txt <REDACTED_FLAG> PS C:\> Set-ExecutionPolicy Bypass -Scope process -Force PS C:\> . .\PrivescCheck.ps1 PS C:\> Invoke-PrivescCheck user@kali$ wes.py systeminfo.txt

Documented artifact:
WinPEAS can be downloaded [here](https://github.com/carlospolop/PEASS-ng/tree/master/winPEAS)

PrivescCheck

PrivescCheck is a PowerShell script that searches common privilege escalation on the target system. It provides an alternative to WinPEAS without requiring the execution of a binary file.

PrivescCheck can be downloaded [here](https://github.com/itm4n/PrivescCheck).

Reminder: To run PrivescCheck on the target system, you may need to bypass the execution policy restrictions. To achieve this, you can use the Set-ExecutionPolicy cmdlet as shown below.

**Expected:** Metasploit

If you already have a Meterpreter shell on the target system, you can use the `multi/recon/local_exploit_suggester` module to list vulnerabilities that may affect the target system and allow you to elevate your privileges on the target system.

Click and continue learning!
*No answer needed*

### Conclusion 

In this room, we have introduced several privilege escalation techniques available in Windows systems. These techniques should provide you with a solid background on the most common paths attackers can take to elevate privileges on a system. Should you be interested in learning about additional techniques, the following resources are available:

    PayloadsAllTheThings - Windows Privilege Escalation (https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/Methodology%20and%20Resources/Windows%20-%20Privilege%20Escalation.md)
    Priv2Admin - Abusing Windows Privileges (https://github.com/gtworek/Priv2Admin)
    RogueWinRM Exploit (https://github.com/antonioC

### analysis: use pwnd with the pass SimplePass123 (just choose pwnd and enter) (command 3)

C:\Windows\system32>whoami wprivesc3\pwnd C:\Windows\system32>type C:\Users\Administrator\Desktop\flag.txt <REDACTED_FLAG> PS C:\> Set-ExecutionPolicy Bypass -Scope process -Force PS C:\> . .\PrivescCheck.ps1 PS C:\> Invoke-PrivescCheck user@kali$ wes.py systeminfo.txt

Documented artifact:
WES-NG: Windows Exploit Suggester - Next Generation

Some exploit suggesting scripts (e.g. winPEAS) will require you to upload them to the target system and run them there. This may cause antivirus software to detect and delete them. To avoid making unnecessary noise that can attract attention, you may prefer to use WES-NG, which will run on your attacking machine (e.g. Kali or TryHackMe AttackBox).

WES-NG is a Python script that can be found and downloaded [here](https://github.com/bitsadmin/wesng).

Once installed, and before using it, type the `wes.py --update` command to update the database. The script will refer to the database it creates to check for missing patches that can result in a vulnerability you can use to elevate your privileges on the target system.

To use the script, you will need to run the `systeminfo` command on the target system. Do not forget to direct the output to a .txt file you will need to move to your attacking machine.

Once this is done, wes.py can be run as follows;

**Expected:** Metasploit

If you already have a Meterpreter shell on the target system, you can use the `multi/recon/local_exploit_suggester` module to list vulnerabilities that may affect the target system and allow you to elevate your privileges on the target system.

Click and continue learning!
*No answer needed*

### Conclusion 

In this room, we have introduced several privilege escalation techniques available in Windows systems. These techniques should provide you with a solid background on the most common paths attackers can take to elevate privileges on a system. Should you be interested in learning about additional techniques, the following resources are available:

    PayloadsAllTheThings - Windows Privilege Escalation (https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/Methodology%20and%20Resources/Windows%20-%20Privilege%20Escalation.md)
    Priv2Admin - Abusing Windows Privileges (https://github.com/gtworek/Priv2Admin)
    RogueWinRM Exploit (https://github.com/antonioC

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Windows Privilege Escalation.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Windows%20Privilege%20Escalation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
