# Cyber Security Challenge 2016: Csc Mainframe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D94B354A700F730`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Reverse Engineering/CSC-Mainframe/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Reverse%20Engineering/CSC-Mainframe/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Reverse Engineering Points: 120 Challenge designer: Jerome Kleinen Description: Goddamnit. Not only have I lost my Windows password but I also can’t remember my credentials for the CSC mainframe. I still have the application that encrypted my mainframe password, but it’s locked within the VM. Can you help me? File Here Hints: For the VM: if you rebooted the VM, you might need to extract it again. For the application: have a look at the API used to encrypt the flag. You might need to use a debugger to get all the parameters just right.

## Concept

Category: Reverse Engineering Points: 120 Challenge designer: Jerome Kleinen Description: Goddamnit. Not only have I lost my Windows password but I also can’t remember my credentials for the CSC mainframe. I still have the application that encrypted my mainframe password, but it’s locked within the VM. Can you help me? File Here Hints: For the VM: if you rebooted the VM, you might need to extract it again. For the application: have a look at the API used to encrypt the flag. You might need to use a debugger to get all the parameters just right.

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: Csc Mainframe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, volatility

## Phases

### analysis: Write-up

There are two parts to this challenge: 1) Gaining access to the VM You need to open the VM in VirtualBox. You will need to make a memory image of the current snapshot. There are several ways to do this (see http://wiki.yobi.be/wiki/RAM_analysis from a fellow Belgian security researcher), but this way works best: From a command prompt, run the following command (add virtualbox to Path): virtualbox --dbg --startvm “CSC” Click debug -> command line and enter .pgmphystofile win8_locked.raw convert t

Documented artifact:
.symfix

.reload

!process 0 0 lsass.exe

**Expected:** show you the password of the “Jerome” user on the VM: “CSC_2016!!!”.

### analysis: Write-up (command 2)

There are two parts to this challenge: 1) Gaining access to the VM You need to open the VM in VirtualBox. You will need to make a memory image of the current snapshot. There are several ways to do this (see http://wiki.yobi.be/wiki/RAM_analysis from a fellow Belgian security researcher), but this way works best: From a command prompt, run the following command (add virtualbox to Path): virtualbox --dbg --startvm “CSC” Click debug -> command line and enter .pgmphystofile win8_locked.raw convert t

Documented artifact:
.process /r /p 

.load mimilib.dll (download latest compiled version of mimikatz from github)

!mimikatz

**Expected:** show you the password of the “Jerome” user on the VM: “CSC_2016!!!”.

### analysis: Write-up (command 3)

There are two parts to this challenge: 1) Gaining access to the VM You need to open the VM in VirtualBox. You will need to make a memory image of the current snapshot. There are several ways to do this (see http://wiki.yobi.be/wiki/RAM_analysis from a fellow Belgian security researcher), but this way works best: From a command prompt, run the following command (add virtualbox to Path): virtualbox --dbg --startvm “CSC” Click debug -> command line and enter .pgmphystofile win8_locked.raw convert t

```bash
Add-Type -Assembly System.Security

$key = "HKCU:\SOFTWARE\CSC\Mainframe Authenticator\CurrentVersion\Credentials"

if (-Not (Test-Path $key)) {

	echo "registry key not found!"

	Exit

}

$SecureStr = (Get-ItemProperty -Path $key)."Data"
$Entropy = [System.Text.Encoding]::ASCII.GetBytes("Jerome`0")

$StringBytes = [Security.Cryptography.ProtectedData]::Unprotect($SecureStr, $Entropy, [Security.Cryptography.DataProtectionScope]::CurrentUser)

$PasswordStr = [System.Text.Encoding]::Unicode.GetString($StringBytes)

Echo $PasswordStr
```

**Expected:** show you the password of the “Jerome” user on the VM: “CSC_2016!!!”.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Reverse Engineering/CSC-Mainframe/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Reverse%20Engineering/CSC-Mainframe/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
