# cyber defenders elasticcase lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE0C3F75E5FD0FDB`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_elasticcase_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_elasticcase_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

ElasticCase Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Medium Tools Used:

## Concept

ElasticCase Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Medium Tools Used:

## Objective

Reproduce the documented solution for cyber defenders elasticcase lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ELK
- 3011 with the root user. What is the command?

## Tools

wget, netcat, python, file

## Phases

### analysis: ELK

Summary: This lab involves using ELK to investigate a multi-stage compromise. The attack began when the user ahmed executed a malicious file called Acount_details.pdf.exe, which established connections to the threat actor’s IP {target_ip}. The threat actor then moved laterally to an Ubuntu host by brute-forcing SSH credentials for the user salem, then downloaded and executed a CVE-2021-4034 privilege escalation exploit from GitHub to gain root access. Subsequently, the threat actor exploited th

**Expected:** event.code : "11" AND file.name : *.*.*
...
event.code : "3" AND process.name : "Acount_details.pdf.exe"
...
file.size : 8704 AND file.extension : "dll"
...
event.code : "1" AND process.name : "cmd.exe" AND process.pid :
"10716"
...
HKLM\SYSTEM\ControlSet001\Control\Lsa\FipsAlgorithmPolicy\Enabled
...
__PSScriptPolicyTest_amokvhry.2yr.ps1
...
process.pid : 11676 AND event.code : 11
...
data_stream.dataset:system.auth AND system.auth.ssh.event:* AND
agent.hostname : "ubuntu"
...
data_stream.dataset:system.auth AND system.auth.ssh.event:* AND
agent.hostname : "ubuntu" AND system.auth.ssh.event : "Failed"
...
data_stream.dataset:system.auth AND system.auth.ssh.event:* AND
agent.hostname : "ubuntu" AND system.auth.ssh.event : "Accepted"
...
host.hostname : "ubuntu" AND user.name : "salem" AND process.args :
*wget*
...
user.name : "salem" AND process.args : "CVE-2021-4034.py"

### analysis: 3011 with the root user. What is the command?

Using the following query: • We can see that the threat actor gets an interactive shell by executing bash -i: Answer: bash -i What is the hostname which alert signal.rule.name: "Netcat Network Activity"? If you navigate back to the Alerts tab, we can see that the rule name "Netcat Network Activity"? was alerted on the CentOS host: Answer: CentOS What is the username who ran netcat? You can find the username in the alert discovered in the previous question. Answer: solr What is the parent process

**Expected:** host.hostname : "ubuntu" AND user.name : "root" AND process.pid :
3011
...
log.file.path : "/var/solr/logs/solr.log"

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_elasticcase_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_elasticcase_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
