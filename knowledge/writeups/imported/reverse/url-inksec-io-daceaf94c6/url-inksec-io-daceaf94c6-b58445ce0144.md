# RogueOne

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55E1DE4A67D18E52`
> Repository: url/inksec-io-daceaf94c6
> Original path: https://inksec.io/blue-team/sherlocks/rogueone/
> Source: https://inksec.io/blue-team/sherlocks/rogueone/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

In this scenario, the Security Information and Event Management (SIEM) system at Forela has detected a series of alerts in a brief period, signaling potential Command and Control (C2) communication originating from an employee, Simon Stark’s, workstation. Despite Simon not observing any anomalies, the IT team conducted a preliminary investigation by reviewing screenshots of his task manager for any unusual processes, but found nothing out of the ordinary. Despite the initial checks showing no apparent issues, the alerts regarding C2 communications continued, prompting the Security Operations Center (SOC) manager to take more stringent measures. The manager decided on two key actions: first, to contain Simon’s workstation to prevent any potential spread of a security threat within the network, and second, to perform a memory dump of the workstation for detailed analysis. As a memory foren

## Concept

In this scenario, the Security Information and Event Management (SIEM) system at Forela has detected a series of alerts in a brief period, signaling potential Command and Control (C2) communication originating from an employee, Simon Stark’s, workstation. Despite Simon not observing any anomalies, the IT team conducted a preliminary investigation by reviewing screenshots of his task manager for any unusual processes, but found nothing out of the ordinary. Despite the initial checks showing no apparent issues, the alerts regarding C2 communications continued, prompting the Security Operations Center (SOC) manager to take more stringent measures. The manager decided on two key actions: first, to contain Simon’s workstation to prevent any potential spread of a security threat within the network, and second, to perform a memory dump of the workstation for detailed analysis. As a memory foren

## Objective

Reproduce the documented solution for RogueOne and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Defense Evasion
- Execution
- Command and Control

## Tools

python, file, volatility, sherlock

## Phases

### analysis: Defense Evasion

Q1 — Please identify the malicious process and confirm process id of malicious process. Start with the process list and look for system process names that are in the wrong place. Real svchost.exe lives in C:\Windows\System32 and is parented by services.exe. One svchost.exe is parented by explorer.exe, which means a user started it by hand. The command line pins it to the user’s Downloads folder, so this is a masquerading binary rather than a service host. Tip: Sort or filter on PPID. Every legit

```python
vol
 -f
 mem
 -o
 work/dump
 windows.dumpfiles
 --virtaddr
```

**Expected:** vol
 -f
 mem
 windows.pslist
...
vol
 -f
 mem
 windows.cmdline
...
vol
 -f
 mem
 windows.pslist
 --pid
 6812
...
vol
 -f
 mem
 windows.filescan
 |
 grep
 -i
 'Downloads.*svchost'
...
md5sum
 work/dump/
*
ImageSectionObject
*
svchost.exe
*
...
date
 -u
 -d
 @1691668690
 '+%d/%m/%Y %H:%M:%S'

### analysis: Execution

Q2 — The SOC team believe the malicious process may spawned another process which enabled threat actor to execute commands. What is the process ID of that child process? From Q1 we have the parent PID. Filter the process list for entries whose PPID is that value. A single cmd.exe hangs off the fake svchost.exe, which is the shell the operator used to run commands. Click to reveal answer 4364 Q5 — We need a timeline to help us scope out the incident and help the wider DFIR team to perform root ca

**Expected:** vol
 -f
 mem
 windows.pslist
 |
 awk
 '$3 == 6812'
...
vol
 -f
 mem
 windows.pslist
 --pid
 6812
...
vol
 -f
 mem
 windows.netscan
 |
 grep
 6812

### analysis: Command and Control

Q4 — In order to find the scope of the incident, the SOC manager has deployed a threat hunting team to sweep across the environment for any indicator of compromise. It would be a great help to the team if you are able to confirm the C2 IP address and ports so our team can utilise these in their sweep. Run windows.netscan and filter on the Q1 PID. The process holds one ESTABLISHED TCP connection to an external address on a high, non-standard port. The foreign address and port together are the swe

**Expected:** vol
 -f
 mem
 windows.netscan
 |
 grep
 6812

## Lessons Learned

- Task Manager shows names, not paths or parents.
- The IT team saw a normal-looking svchost.exe and moved on.
- Triage should compare image path and parent: any svchost.exe outside System32 or not parented by services.exe is a high-confidence detection, and EDR rules for it are cheap.
- Executables running from user-writable folders deserve an alert.
- Nothing legitimate starts a system-named binary out of Downloads.
- AppLocker or WDAC path rules would have blocked it, and a Sysmon process-create rule on \Downloads\ image paths would have flagged it.

## Source

- Repository: `url/inksec-io-daceaf94c6`
- Path: `https://inksec.io/blue-team/sherlocks/rogueone/`
- Commit: ``
- URL: https://inksec.io/blue-team/sherlocks/rogueone/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
