# Relevant Penetration Testing Report

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A4222F498B862C79`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/Relevant/report.pdf
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Relevant/report.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

I was tasked with performing an internal penetration test towards the virtual environment that the client has provided. An internal penetration test is a dedicated attack against internally connected systems. The focus of this test is to perform attacks, similar to those of a hacker and attempt to infiltrate the client’s virtual environment. My overall objective was to evaluate the network, identify systems, and exploit flaws while reporting the findings back to the client. When performing the internal penetration test, there were several alarming vulnerabilities that were identified on the client’s virtual environment. When performing the attacks, I was able to gain access to the client’s provided virtual environment machine, primarily due to outdated patches and poor security configurations. During the testing, I had administrative level access to the system. All system was successfull

## Concept

I was tasked with performing an internal penetration test towards the virtual environment that the client has provided. An internal penetration test is a dedicated attack against internally connected systems. The focus of this test is to perform attacks, similar to those of a hacker and attempt to infiltrate the client’s virtual environment. My overall objective was to evaluate the network, identify systems, and exploit flaws while reporting the findings back to the client. When performing the internal penetration test, there were several alarming vulnerabilities that were identified on the client’s virtual environment. When performing the attacks, I was able to gain access to the client’s provided virtual environment machine, primarily due to outdated patches and poor security configurations. During the testing, I had administrative level access to the system. All system was successfull

## Objective

1

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.1 Information Gathering
- {target_ip}.1 SMB on Port 139, 445
- {target_ip} First Initial Foothold
- {target_ip} Second Initial Foothold

## Tools

nmap, curl, netcat, python, file, smbclient

## Phases

### recon: 3.1 Information Gathering

The information gathering portion of a penetration test focuses on identifying the scope of the pen- etration test. During this penetration test, I was tasked with exploiting the client’s provided virtual environment. The specific IP addresse was: .

**Expected:** {target_ip}

### analysis: {target_ip}.1 SMB on Port 139, 445

siunam 6 Relevant Penetration Testing Report 2022-08-21 Found share, and it has file. siunam 7 Relevant Penetration Testing Report 2022-08-21 Found 2 users and their passwords: Username:bob Password:<REDACTED_SECRET> Username:bill Password:<REDACTED_SECRET> Vulnerability Explanation: SMB share allows anyone to login, and critical file is saved insecurely. Vulnerability Fix: Configure SMB share to be not available to guest, save critical file securely, such as don’t save in an publicly availabl

**Expected:** smbclient
...
nt4wrksv
passwords.txt
...
nt4wrksv
...
nt4wrksv
...
EternalBlue
ms17-010

### exploitation: {target_ip} First Initial Foothold

Explotating or : We can use a python exploit from https://github.com/3ndG4me/AutoBlue-MS17-010 to gain an initial foothold to the client’s virtual environment. siunam 9 Relevant Penetration Testing Report 2022-08-21 Executing the python exploit using the following options: • to specify the SMB port The credential to connect. In this case I will use the user’s credential siunam 10 Relevant Penetration Testing Report 2022-08-21 As we can see, we are , which is have the administrator privilege in W

**Expected:** EternalBlue
...
ms17-010
...
-port
...
Bob
...
nt authority\system

### exploitation: {target_ip} Second Initial Foothold

In HTTP on port 49663, we can find that the SMB share named is open in the HTTP port on 49663. Which could allow attacker to upload malicious file on the SMB share, and gain an initial foothold. First, I will check the SMB share is allow upload any file or not: siunam 12 Relevant Penetration Testing Report 2022-08-21 If the SMB share allows anyone to upload any file, attackers can gain an initial foothold on the target machine. Next, I will first generate a reverse shell, setup a listener, and u

**Expected:** nt4wrksv
...
nt4wrksv

### analysis: SMB

share: siunam 13 Relevant Penetration Testing Report 2022-08-21 Finally, trigger the reverse shell via : siunam 14 Relevant Penetration Testing Report 2022-08-21 Vulnerability Explanation: The SMB share named is open to HTTP on port 49663, and the SMB share allows anyone to upload any files. Hence, an attacker could upload a malicious file to the SMB share and gain an initial foothold on the target machine via triggering the reverse shell on port 49663. siunam 15 Relevant Penetration Testing Rep

```bash
curl
```

**Expected:** ASPX
nc
nt4wrksv
...
nt4wrksv
...
nt4wrksv
...
nt4wrksv

### privilege_escalation: {target_ip} Privilege Escalation

System info: siunam 16 Relevant Penetration Testing Report 2022-08-21 By viewing the system info, we can see that the client’s virtual environment machine is using . Since is a service account, it has privilege called , which could be abused for privilege escalation to , who has administrator privilege. PrintSpoofer: Armed with the above information, we can use PrintSpoofer to escalate our privilege to . First, upload to the target machine: siunam 17 Relevant Penetration Testing Report 2022-08-2

**Expected:** Windows
...
Server 2016 Standard Evaluation 10.0.14393 N/A Build 14393
...
iis apppool\defaultapppool
SeImperson-
...
atePrivilege
NT AUTHORITY\SYSTEM
...
SYSTEM
...
PrintSpoofer64.exe
...
nt authority\system
...
SeImpersonatePrivilege
SeAssignPrimaryTokenPrivilege
...
CreatePro-
...
cessWithToken()
SeImpersonatePrivilege
CreateProcessAsUser()
...
SeAssignPrimaryTokenPrivilege

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/Relevant/report.pdf`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Relevant/report.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
