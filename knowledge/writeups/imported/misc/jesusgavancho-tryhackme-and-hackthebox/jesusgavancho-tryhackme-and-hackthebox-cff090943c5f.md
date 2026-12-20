# Intro to Endpoint Security

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-838E03EA9893A1BD`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Intro to Endpoint Security.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20to%20Endpoint%20Security.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

In this room, we will introduce the fundamentals of endpoint security monitoring, essential tools, and high-level methodology. This room gives an overview of determining a malicious activity from an endpoint and mapping its related events. To start with, we will tackle the following topics to build a stepping stone on how to deal with Endpoint Security Monitoring. Endpoint Security Fundamentals Endpoint Logging and Monitoring Endpoint Log Analysis At the end of this room, we will have a threat simulation wherein you need to investigate and remediate the infected machines. This activity may require you first to understand the fundamentals of endpoint security monitoring to complete it. Now, l

## Concept

﻿Event Correlation Event correlation identifies significant relationships from multiple log sources such as application logs, endpoint logs, and network logs. Event correlation deals with identifying significant artefacts co-existing from different log sources and connecting each related artefact. For example, a network connection log may exist in various log sources such as Sysmon logs (Event ID 3: Network Connection) and Firewall Logs. The Firewall log may provide the source and destination IP, source and destination port, protocol, and the action taken. In contrast, Sysmon logs may give the process that invoked the network connection and the user running the process. With this information

## Objective

Reproduce the documented solution for Intro to Endpoint Security and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Endpoint Logging and Monitoring
- Endpoint Logging and Monitoring (command 2)

## Tools

file, wireshark

## Phases

### analysis: Endpoint Logging and Monitoring

From the previous task, we have learned basic knowledge about the Windows Operating system﻿ in terms of baseline processes and essential tools to analyze events and artefacts running on the machine. However, this only limits us from observing real-time events. With this, we will introduce the importance of endpoint logging, which enables us to audit significant events across different endpoints, collect and aggregate them for searching capabilities, and better automate the detection of anomalies

Documented artifact:
C:\Users\Administrator\> osqueryi
Using a virtual database. Need help, type 'help'
osquery>

**Expected:** shown below.

### analysis: Endpoint Logging and Monitoring (command 2)

From the previous task, we have learned basic knowledge about the Windows Operating system﻿ in terms of baseline processes and essential tools to analyze events and artefacts running on the machine. However, this only limits us from observing real-time events. With this, we will introduce the importance of endpoint logging, which enables us to audit significant events across different endpoints, collect and aggregate them for searching capabilities, and better automate the detection of anomalies

Documented artifact:
osquery> select pid,name,path from processes where name='lsass.exe';
+-----+-----------+-------------------------------+
| pid | name      | path                          |
+-----+-----------+-------------------------------+
| 748 | lsass.exe | C:\Windows\System32\lsass.exe |
+-----+-----------+-------------------------------+
osquery>

**Expected:** shown below.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Intro to Endpoint Security.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20to%20Endpoint%20Security.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
