---
id: challenge-evading-logging-and-monitoring-2f2628
name: Evading Logging and Monitoring
description: One of the largest obstacles in an attacker’s path is logging and monitoring. Unlike anti-virus and EDR (Endpoint Detection and Response) solutions, logging creates a physical record of activity that can be analyzed for malicious activity. How a device is monitored will depend on the environment and preferences of the corporation. Teams may decide not to monitor some devices at all. Generally, a monitoring solution will begin at the host device, collecting application or event logs. Once logs are created, they can be kept on the device or sent to an event collector/forwarder. Once they are off
category: crypto
triggers: [evading logging and monitoring, xor, unknown, evading, logging, monitoring]
tools: [file, john]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-7a6c26576726
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Evading Logging and Monitoring

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-7a6c26576726.json` (`TECH-641489731DDAB597`)
**Source validation:** `imported`

## When to use

- Evading Logging and Monitoring
- xor
- Unknown

## Steps

### 1. Event Tracing

As previously mentioned, almost all event logging capability within Windows is handled from ETW at both the application and kernel level. While there are other services in place like Event Logging and Trace Logging, these are either extensions of ETW or less prevalent to attackers. Component Purpose Controllers Build and configure sessions Providers Generate events Consumers Interpret events We will cover each component and how it is instrumented in more depth in the next task. While less import

**Expected:** Event ID:4624 Source:Security Category:Logon/Logoff Message:An account was successfully logged on. Subject: Security ID: NT AUTHORITY\\SYSTEM Account Name: WORKSTATION123$ ... [ snip ] ... Logon Type: 7 New Logon: Security ID: CORPDOMAIN\\john.doe Account Name: john.doe ... [ snip ] ... Process Information: Process ID: 0x314

### 2. Reflection for Fun and Silence

Within PowerShell, ETW providers are loaded into the session from a .NET assembly: PSEtwLogProvider. From the Microsoft docs, "Assemblies form the fundamental units of deployment, version control, reuse, activation scoping, and security permissions for .NET-based applications." .NET assemblies may seem foreign; however, we can make them more familiar by knowing they take shape in familiar formats such as an exe (executable) or a dll (dynamic-link library). In a PowerShell session, most .NET asse Documented artifact: Before PS C:\Users\Administrator> Get-WinEvent -FilterHashtable @{ProviderName="Microsoft-Windows-PowerShell"; Id=4104} | Measure | % Count 7 PS C:\Users\Administrator> whoami Tryhackme\administrator PS C:\Users\Administrator> Get-WinEvent -FilterHashtable @{ProviderName="Microsoft-Windows-PowerShell"; Id=4104} | Measure | % Count 11

### 3. Reflection for Fun and Silence (command 2)

Within PowerShell, ETW providers are loaded into the session from a .NET assembly: PSEtwLogProvider. From the Microsoft docs, "Assemblies form the fundamental units of deployment, version control, reuse, activation scoping, and security permissions for .NET-based applications." .NET assemblies may seem foreign; however, we can make them more familiar by knowing they take shape in familiar formats such as an exe (executable) or a dll (dynamic-link library). In a PowerShell session, most .NET asse Documented artifact: After PS C:\Users\Administrator>.\reflection.ps1 PS C:\Users\Administrator> Get-WinEvent -FilterHashtable @{ProviderName="Microsoft-Windows-PowerShell"; Id=4104} | Measure | % Count 18 PS C:\Users\Administrator> whoami Tryhackme\administrator PS C:\Users\Administrator> Get-WinEvent -FilterHashtable @{ProviderName="Microsoft-Windows-PowerShell"; Id=4104} | Measure | % Count 18

### 4. Patching Tracing Functions

ETW is loaded from the runtime of every new process, commonly originating from the CLR (Common Language Runtime). Within a new process, ETW events are sent from the userland and issued directly from the current process. An attacker can write pre-defined opcodes to an in-memory function of ETW to patch and disable functionality. Before diving into the specific details of this technique, let’s observe what patching may look like at a high level. At its most basic definition, we are trying to force Documented artifact: int x = 1 int y = 3 return x + y // output: 4 int x = 1 return x int y = 3 return x + y // output: 1

**Expected:** return before reaching the function we want to patch.

### 5. Providers via Policy

ETW has a lot of coverage out of the box, but it will disable some features unless specified because of the amount of logs they can create. These features can be enabled by modifying the GPO (Group Policy Object) settings of their parent policy. Two of the most popular GPO providers provide coverage over PowerShell, including script block logging and module logging. Script block logging will log any script blocks executed within a PowerShell session. Introduced in PowerShell v4 and improved in P Documented artifact: Event ID:4104 Source:Microsoft-Windows-PowerShell Category:Execute a Remote Command Log:Microsoft-Windows-PowerShell/Operational Message:Creating Scriptblock text (1 of 1): Write-Host PowerShellV5ScriptBlockLogging ScriptBlock ID: 6d90e0bb-e381-4834-8fe2-5e076ad267b3 Path:

**Expected:** Event ID:4103 Source:Microsoft-Windows-PowerShell Category:Executing Pipeline Log:Microsoft-Windows-PowerShell/Operational Message:CommandInvocation(Write-Host): "Write-Host" ParameterBinding(Write-Host): name="Object"; value="TestPowerShellV5" Context: Severity = Informational Host Name = ConsoleHost ... [snip] ... User = DOMAIN\\username Connected User = Shell ID = Microsoft.PowerShell

### 6. Group Policy Takeover

The module logging and script block logging providers are both enabled from a group policy, specifically Administrative Templates -> Windows Components -> Windows PowerShell. As mentioned in task 4, Within a PowerShell session, system assemblies are loaded in the same security context as users. This means an attacker has the same privilege level as the assemblies that cache GPO settings. Using reflection, an attacker can obtain the utility dictionary and modify the group policy for either PowerS Documented artifact: Before PS C:\Users\Administrator\Desktop> Get-WinEvent -FilterHashtable @{ProviderName="Microsoft-Windows-PowerShell"; Id=4104} | Measure | % Count 0 PS C:\Users\Administrator\Desktop> whoami Tryhackme\administrator PS C:\Users\Administrator\Desktop> Get-WinEvent -FilterHashtable @{ProviderName="Microsoft-Windows-PowerShell"; Id=4104} | Measure | % Count 3 arrow pointing down After PS C:\Users\Administrator\Desktop> .\gpo-bypass.ps1 PS C:\Users\Administrator\Desktop> Get-Wi

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
