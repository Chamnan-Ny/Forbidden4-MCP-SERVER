# Kerberos Double Hop Problem

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D4165932D0557E5`
> Repository: shishirsub10/hacktricks
> Original path: windows-hardening/active-directory-methodology/kerberos-double-hop-problem.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/kerberos-double-hop-problem.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The Kerberos "Double Hop" problem appears when an attacker attempts to use Kerberos authentication across two hops, for example using PowerShell/WinRM. When an authentication occurs through Kerberos, credentials aren't cached in memory. Therefore, if you run mimikatz you won't find credentials of the user in the machine even if he is running processes. This is because when connecting with Kerberos these are the steps: 1. User1 provides credentials and domain controller returns a Kerberos TGT to the User1. 2. User1 uses TGT to request a service ticket to connect to Server1. 3. User1 connects to Server1 and provides service ticket. 4. Server1 doesn't have credentials of User1 cached or the TGT

## Concept

The Kerberos "Double Hop" problem appears when an attacker attempts to use Kerberos authentication across two hops, for example using PowerShell/WinRM. When an authentication occurs through Kerberos, credentials aren't cached in memory. Therefore, if you run mimikatz you won't find credentials of the user in the machine even if he is running processes. This is because when connecting with Kerberos these are the steps: 1. User1 provides credentials and domain controller returns a Kerberos TGT to the User1. 2. User1 uses TGT to request a service ticket to connect to Server1. 3. User1 connects to Server1 and provides service ticket. 4. Server1 doesn't have credentials of User1 cached or the TGT

## Objective

Reproduce the documented solution for Kerberos Double Hop Problem and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CredSSP
- Invoke Command
- Register PSSession Configuration
- PortForwarding

## Tools

evil-winrm

## Phases

### analysis: CredSSP

Another way to avoid this problem which is notably insecure is Credential Security Support Provider. From Microsoft: CredSSP authentication delegates the user credentials from the local computer to a remote computer. This practice increases the security risk of the remote operation. If the remote computer is compromised, when credentials are passed to it, the credentials can be used to control the network session. It is highly recommended that CredSSP be disabled on production systems, sensitive

```bash
Invoke-Command -ComputerName bizintel -Credential ta\redsuit -ScriptBlock {
    Get-WSManCredSSP
}
```

### analysis: Invoke Command

To address the double hop issue, a method involving a nested Invoke-Command is presented. This does not solve the problem directly but offers a workaround without needing special configurations. The approach allows executing a command (hostname) on a secondary server through a PowerShell command executed from an initial attacking machine or through a previously established PS-Session with the first server. Here's how it's done: Alternatively, establishing a PS-Session with the first server and r

```bash
$cred = Get-Credential ta\redsuit
Invoke-Command -ComputerName bizintel -Credential $cred -ScriptBlock {
    Invoke-Command -ComputerName secdev -Credential $cred -ScriptBlock {hostname}
}
```

### analysis: Register PSSession Configuration

A solution to bypass the double hop problem involves using Register-PSSessionConfiguration with Enter-PSSession. This method requires a different approach than evil-winrm and allows for a session that does not suffer from the double hop limitation.

```bash
Register-PSSessionConfiguration -Name doublehopsess -RunAsCredential domain_name\username
Restart-Service WinRM
Enter-PSSession -ConfigurationName doublehopsess -ComputerName  -Credential domain_name\username
klist
```

### analysis: PortForwarding

For local administrators on an intermediary target, port forwarding allows requests to be sent to a final server. Using netsh, a rule can be added for port forwarding, alongside a Windows firewall rule to allow the forwarded port.

```bash
netsh interface portproxy add v4tov4 listenport=5446 listenaddress={target_ip} connectport=5985 connectaddress={target_ip}
netsh advfirewall firewall add rule name=fwd dir=in action=allow protocol=TCP localport=5446
```

### analysis: winrs.exe

winrs.exe can be used for forwarding WinRM requests, potentially as a less detectable option if PowerShell monitoring is a concern. The command below demonstrates its use:

```bash
winrs -r:http://bizintel:5446 -u:ta\redsuit -p:2600leet hostname
```

### analysis: OpenSSH Installation Steps

1. Download and move the latest OpenSSH release zip to the target server. 2. Unzip and run the Install-sshd.ps1 script. 3. Add a firewall rule to open port 22 and verify SSH services are running. To resolve Connection reset errors, permissions might need to be updated to allow everyone read and execute access on the OpenSSH directory.

```bash
icacls.exe "C:\Users\redsuit\Documents\ssh\OpenSSH-Win64" /grant Everyone:RX /T
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `windows-hardening/active-directory-methodology/kerberos-double-hop-problem.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/active-directory-methodology/kerberos-double-hop-problem.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
