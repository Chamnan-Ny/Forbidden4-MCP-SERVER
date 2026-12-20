---
id: challenge-kerberos-double-hop-problem-4ccd7c
name: Kerberos Double Hop Problem
description: The Kerberos "Double Hop" problem appears when an attacker attempts to use Kerberos authentication across two hops, for example using PowerShell/WinRM. When an authentication occurs through Kerberos, credentials aren't cached in memory. Therefore, if you run mimikatz you won't find credentials of the user in the machine even if he is running processes. This is because when connecting with Kerberos these are the steps: 1. User1 provides credentials and domain controller returns a Kerberos TGT to the User1. 2. User1 uses TGT to request a service ticket to connect to Server1. 3. User1 connects to
category: misc
triggers: [kerberos double hop problem, general, unknown, kerberos, double, hop, problem]
tools: [evil-winrm]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-af75f1562bfa
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Kerberos Double Hop Problem

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-af75f1562bfa.json` (`TECH-4D4165932D0557E5`)
**Source validation:** `imported`

## When to use

- Kerberos Double Hop Problem
- general
- Unknown

## Steps

### 1. CredSSP

Another way to avoid this problem which is notably insecure is Credential Security Support Provider. From Microsoft: CredSSP authentication delegates the user credentials from the local computer to a remote computer. This practice increases the security risk of the remote operation. If the remote computer is compromised, when credentials are passed to it, the credentials can be used to control the network session. It is highly recommended that CredSSP be disabled on production systems, sensitive

```bash
Invoke-Command -ComputerName bizintel -Credential ta\redsuit -ScriptBlock {
    Get-WSManCredSSP
}
```

### 2. Invoke Command

To address the double hop issue, a method involving a nested Invoke-Command is presented. This does not solve the problem directly but offers a workaround without needing special configurations. The approach allows executing a command (hostname) on a secondary server through a PowerShell command executed from an initial attacking machine or through a previously established PS-Session with the first server. Here's how it's done: Alternatively, establishing a PS-Session with the first server and r

```bash
$cred = Get-Credential ta\redsuit
Invoke-Command -ComputerName bizintel -Credential $cred -ScriptBlock {
    Invoke-Command -ComputerName secdev -Credential $cred -ScriptBlock {hostname}
}
```

### 3. Register PSSession Configuration

A solution to bypass the double hop problem involves using Register-PSSessionConfiguration with Enter-PSSession. This method requires a different approach than evil-winrm and allows for a session that does not suffer from the double hop limitation.

```bash
Register-PSSessionConfiguration -Name doublehopsess -RunAsCredential domain_name\username
Restart-Service WinRM
Enter-PSSession -ConfigurationName doublehopsess -ComputerName  -Credential domain_name\username
klist
```

### 4. PortForwarding

For local administrators on an intermediary target, port forwarding allows requests to be sent to a final server. Using netsh, a rule can be added for port forwarding, alongside a Windows firewall rule to allow the forwarded port.

```bash
netsh interface portproxy add v4tov4 listenport=5446 listenaddress={target_ip} connectport=5985 connectaddress={target_ip}
netsh advfirewall firewall add rule name=fwd dir=in action=allow protocol=TCP localport=5446
```

### 5. winrs.exe

winrs.exe can be used for forwarding WinRM requests, potentially as a less detectable option if PowerShell monitoring is a concern. The command below demonstrates its use:

```bash
winrs -r:http://bizintel:5446 -u:ta\redsuit -p:2600leet hostname
```

### 6. OpenSSH Installation Steps

1. Download and move the latest OpenSSH release zip to the target server. 2. Unzip and run the Install-sshd.ps1 script. 3. Add a firewall rule to open port 22 and verify SSH services are running. To resolve Connection reset errors, permissions might need to be updated to allow everyone read and execute access on the OpenSSH directory.

```bash
icacls.exe "C:\Users\redsuit\Documents\ssh\OpenSSH-Win64" /grant Everyone:RX /T
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
