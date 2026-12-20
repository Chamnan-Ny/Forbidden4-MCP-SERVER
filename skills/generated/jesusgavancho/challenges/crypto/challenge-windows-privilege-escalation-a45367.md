---
id: challenge-windows-privilege-escalation-a45367
name: Windows Privilege Escalation
description: During a penetration test, you will often have access to some Windows hosts with an unprivileged user. Unprivileged users will hold limited access, including their files and folders only, and have no means to perform administrative tasks on the host, preventing you from having complete control over your target. This room covers fundamental techniques that attackers can use to elevate privileges in a Windows environment, allowing you to use any initial unprivileged foothold on a host to escalate to an administrator account, where possible. If you want to brush up on your skills first, you can h
category: crypto
triggers: [windows privilege escalation, general, unknown, windows, privilege, escalation]
tools: [wget, netcat, python, strings, file, responder]
artifacts: [.txt, .png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-1d6df34c5a81
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [impacket, sonic-visualiser]
---
# Windows Privilege Escalation

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-1d6df34c5a81.json` (`TECH-4526D2A693F2E875`)
**Source validation:** `imported`

## When to use

- Windows Privilege Escalation
- general
- Unknown

## Steps

### 1. Harvesting Passwords from Usual Spots

The easiest way to gain access to another user is to gather credentials from a compromised machine. Such credentials could exist for many reasons, including a careless user leaving them around in plaintext files; or even stored by some software like browsers or email clients. This task will present some known places to look for passwords on a Windows system. Before going into the task, remember to click the Start Machine button. You will be using the same machine throughout tasks 3 to 5. If you Documented artifact: Administrator thm.local MyPassword123

**Expected:** Note: The command above will only work from cmd.exe, as Powershell won't recognize %userprofile% as an environment variable. To read the file from Powershell, you'd have to replace `%userprofile%` with `$Env:userprofile`. ... Saved Windows Credentials Windows allows us to use other users' credentials. This function also gives the option to save these credentials on the system. The command below will list saved credentials: ... While you can't see the actual passwords, if you notice any credentia

### 2. Harvesting Passwords from Usual Spots (command 2)

The easiest way to gain access to another user is to gather credentials from a compromised machine. Such credentials could exist for many reasons, including a careless user leaving them around in plaintext files; or even stored by some software like browsers or email clients. This task will present some known places to look for passwords on a Windows system. Before going into the task, remember to click the Start Machine button. You will be using the same machine throughout tasks 3 to 5. If you Documented artifact: IIS Configuration Internet Information Services (IIS) is the default web server on Windows installations. The configuration of websites on IIS is stored in a file called web.config and can store passwords for databases or configured authentication mechanisms. Depending on the installed version of IIS, we can find web.config in one of the following locations: C:\inetpub\wwwroot\web.config C:\Windows\Microsoft.NET\Framework64\v4.0.30319\Config\web.config Here is a quick way to

**Expected:** Note: The command above will only work from cmd.exe, as Powershell won't recognize %userprofile% as an environment variable. To read the file from Powershell, you'd have to replace `%userprofile%` with `$Env:userprofile`. ... Saved Windows Credentials Windows allows us to use other users' credentials. This function also gives the option to save these credentials on the system. The command below will list saved credentials: ... While you can't see the actual passwords, if you notice any credentia

### 3. Harvesting Passwords from Usual Spots (command 3)

The easiest way to gain access to another user is to gather credentials from a compromised machine. Such credentials could exist for many reasons, including a careless user leaving them around in plaintext files; or even stored by some software like browsers or email clients. This task will present some known places to look for passwords on a Windows system. Before going into the task, remember to click the Start Machine button. You will be using the same machine throughout tasks 3 to 5. If you Documented artifact: Retrieve Credentials from Software: PuTTY PuTTY is an SSH client commonly found on Windows systems. Instead of having to specify a connection's parameters every single time, users can store sessions where the IP, user and other configurations can be stored for later use. While PuTTY won't allow users to store their SSH password, it will store proxy configurations that include cleartext authentication credentials. To retrieve the stored proxy credentials, you can search under

**Expected:** Note: The command above will only work from cmd.exe, as Powershell won't recognize %userprofile% as an environment variable. To read the file from Powershell, you'd have to replace `%userprofile%` with `$Env:userprofile`. ... Saved Windows Credentials Windows allows us to use other users' credentials. This function also gives the option to save these credentials on the system. The command below will list saved credentials: ... While you can't see the actual passwords, if you notice any credentia

### 4. use pwnd with the pass SimplePass123 (just choose pwnd and enter)

C:\Windows\system32>whoami wprivesc3\pwnd C:\Windows\system32>type C:\Users\Administrator\Desktop\flag.txt <REDACTED_FLAG> PS C:\> Set-ExecutionPolicy Bypass -Scope process -Force PS C:\> . .\PrivescCheck.ps1 PS C:\> Invoke-PrivescCheck user@kali$ wes.py systeminfo.txt Documented artifact: ![[Pasted image 20220902121217.png]] Get the flag on the Administrator's desktop. *<REDACTED_FLAG> * ### Tools of the Trade Several scripts exist to conduct system enumeration in ways similar to the ones seen in the previous task. These tools can shorten the enumeration process time and uncover different potential privilege escalation vectors. However, please remember that automated tools can sometimes miss privilege escalation. Below are a few tools commonly used to identify privilege escalation vectors. Feel free to run them against any of the machines in this room and see if the results match the discussed attack vectors. WinPEAS WinPEAS is a script developed to enumerate the target system to unco

**Expected:** Metasploit If you already have a Meterpreter shell on the target system, you can use the `multi/recon/local_exploit_suggester` module to list vulnerabilities that may affect the target system and allow you to elevate your privileges on the target system. Click and continue learning! *No answer needed* ### Conclusion In this room, we have introduced several privilege escalation techniques available in Windows systems. These techniques should provide you with a solid background on the most common 

### 5. use pwnd with the pass SimplePass123 (just choose pwnd and enter) (command 2)

C:\Windows\system32>whoami wprivesc3\pwnd C:\Windows\system32>type C:\Users\Administrator\Desktop\flag.txt <REDACTED_FLAG> PS C:\> Set-ExecutionPolicy Bypass -Scope process -Force PS C:\> . .\PrivescCheck.ps1 PS C:\> Invoke-PrivescCheck user@kali$ wes.py systeminfo.txt Documented artifact: WinPEAS can be downloaded [here](https://github.com/carlospolop/PEASS-ng/tree/master/winPEAS) PrivescCheck PrivescCheck is a PowerShell script that searches common privilege escalation on the target system. It provides an alternative to WinPEAS without requiring the execution of a binary file. PrivescCheck can be downloaded [here](https://github.com/itm4n/PrivescCheck). Reminder: To run PrivescCheck on the target system, you may need to bypass the execution policy restrictions. To achieve this, you can use the Set-ExecutionPolicy cmdlet as shown below.

**Expected:** Metasploit If you already have a Meterpreter shell on the target system, you can use the `multi/recon/local_exploit_suggester` module to list vulnerabilities that may affect the target system and allow you to elevate your privileges on the target system. Click and continue learning! *No answer needed* ### Conclusion In this room, we have introduced several privilege escalation techniques available in Windows systems. These techniques should provide you with a solid background on the most common 

### 6. use pwnd with the pass SimplePass123 (just choose pwnd and enter) (command 3)

C:\Windows\system32>whoami wprivesc3\pwnd C:\Windows\system32>type C:\Users\Administrator\Desktop\flag.txt <REDACTED_FLAG> PS C:\> Set-ExecutionPolicy Bypass -Scope process -Force PS C:\> . .\PrivescCheck.ps1 PS C:\> Invoke-PrivescCheck user@kali$ wes.py systeminfo.txt Documented artifact: WES-NG: Windows Exploit Suggester - Next Generation Some exploit suggesting scripts (e.g. winPEAS) will require you to upload them to the target system and run them there. This may cause antivirus software to detect and delete them. To avoid making unnecessary noise that can attract attention, you may prefer to use WES-NG, which will run on your attacking machine (e.g. Kali or TryHackMe AttackBox). WES-NG is a Python script that can be found and downloaded [here](https://github.com/bitsadmin/wesng). Once installed, and before using it, type the `wes.py --update` command to update the database. The script will refer to the database it creates to check for missing patches that can result in a vulnerabi

**Expected:** Metasploit If you already have a Meterpreter shell on the target system, you can use the `multi/recon/local_exploit_suggester` module to list vulnerabilities that may affect the target system and allow you to elevate your privileges on the target system. Click and continue learning! *No answer needed* ### Conclusion In this room, we have introduced several privilege escalation techniques available in Windows systems. These techniques should provide you with a solid background on the most common 

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
