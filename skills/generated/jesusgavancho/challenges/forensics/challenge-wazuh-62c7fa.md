---
id: challenge-wazuh-62c7fa
name: Wazuh
description: Welcome to a room showcasing the capabilities of the Wazuh EDR software solution. In this room, you can expect to learn the following things: What is an EDR and why are they useful solutions Where an EDR like Wazuh is used Accessing Wazuh Navigating Wazuh Learning about Wazuh rules and alerts Digesting logs to view specific events on devices including Linux and Windows How you can extend Wazuh using plugins and its API Firstly, let's understand what EDR solutions are exactly. Endpoint detection and response (EDR) are a series of tools and applications that monitor devices for an activity that 
category: forensics
triggers: [wazuh, log_analysis, unknown]
tools: [curl, netcat, python, file, tcpdump, docker]
artifacts: [.log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-97fc2516ed6b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Wazuh

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-97fc2516ed6b.json` (`TECH-F5D6B5F71B716693`)
**Source validation:** `imported`

## When to use

- Wazuh
- log_analysis
- Unknown

## Steps

### 1. Monitoring Logons with Wazuh

Wazuh's security event monitor is capable to actively record both successful and unsuccessful authentication attempts. The rule with an id of 5710 detects attempted connections that are unsuccessful for the SSH protocol. Let's look at this animated picture below as an example. The alert was created because someone tried to log onto the agent "ip-10-10-73- 118" with the user "cmnatic" which does not exist. I have summarized this alert into the table below: Field Value Description agent.ip 10.10.7 Documented artifact: ubuntu@wazuh-server:~$ sudo less /var/ossec/logs/alerts/alerts.log ** Alert 1634284538.566764: - pam,syslog,authentication_success,pci_dss_10.2.5,gpg13_7.8,gpg13_7.9,gdpr_IV_32.2,hipaa_164.312.b,ni> 2021 Oct 15 07:55:38 ip-10-10-218-190->/var/log/auth.log Rule: 5501 (level 3) -> 'PAM: Login session opened.' User: root Oct 15 07:55:37 ip-10-10-218-190 sudo: pam_unix(sudo:session): session opened for user root by ubuntu(uid=0) uid: 0

### 2. Collecting Windows Logs with Wazuh

All sorts of actions and events are captured and recorded on a Windows operating system. This includes authentication attempts, networking connections, files that were accessed, and the behaviours of applications and services. This information is stored in the Windows event log using a tool called Sysmon. We can use the Wazuh agent to aggregate these events recorded by _Sysmon_ for processing to the Wazuh manager. Now, we will need to configure both the Wazuh agent and the Sysmon application. Sy Documented artifact: Sysmon schemaversion="3.30" HashAlgorithms md5 /HashAlgorithms EventFiltering !--SYSMON EVENT ID 1 : PROCESS CREATION-- ProcessCreate onmatch="include" Image condition="contains" powershell.exe /Image /ProcessCreate !--SYSMON EVENT ID 2 : FILE CREATION TIME RETROACTIVELY CHANGED IN THE FILESYSTEM-- FileCreateTime onmatch="include" /FileCreateTime !--SYSMON EVENT ID 3 : NETWORK CONNECTION INITIATED-- NetworkConnect onmatch="include" /NetworkConnect !--SYSMON EVENT ID 4 : RES

**Expected:** return to our Event Viewer.

### 3. Collecting Windows Logs with Wazuh (command 2)

All sorts of actions and events are captured and recorded on a Windows operating system. This includes authentication attempts, networking connections, files that were accessed, and the behaviours of applications and services. This information is stored in the Windows event log using a tool called Sysmon. We can use the Wazuh agent to aggregate these events recorded by _Sysmon_ for processing to the Wazuh manager. Now, we will need to configure both the Wazuh agent and the Sysmon application. Sy Documented artifact: Microsoft-Windows-Sysmon/Operational eventchannel

**Expected:** return to our Event Viewer.

### 4. Collecting Windows Logs with Wazuh (command 3)

All sorts of actions and events are captured and recorded on a Windows operating system. This includes authentication attempts, networking connections, files that were accessed, and the behaviours of applications and services. This information is stored in the Windows event log using a tool called Sysmon. We can use the Wazuh agent to aggregate these events recorded by _Sysmon_ for processing to the Wazuh manager. Now, we will need to configure both the Wazuh agent and the Sysmon application. Sy Documented artifact: sysmon_event1 \\powershell.exe||\\.ps1||\\.ps2 Sysmon - Event 1: Bad exe: $(sysmon.image) sysmon_event1,powershell_execution,

**Expected:** return to our Event Viewer.

### 5. Collecting Linux Logs with Wazuh

Capturing logs from a Linux agent is a simple process similar to capturing events from a Windows agent. We will be using Wazuh’s log collector service to create an entry on the agent to instruct what logs should be sent to the Wazuh management server. For example, in this task, we will be monitoring the logs of an Apache2 web server. To begin, let’s configure the log collector service on a Linux server running the Wazuh agent. Wazuh comes with many rules that enable Wazuh to analyze log files an Documented artifact: /var/log/example.log syslog

### 6. Auditing Commands on Linux with Wazuh

Wazuh utilises the auditd package that can be installed on Wazuh agents running on Debian/Ubuntu and CentOS operating systems. In this task, we will be using auditdon a Ubuntu system. Auditdmonitors the system for certain actions and events and will write this to a log file. We can then use the log collector module on a Wazuh agent to read this log file and send it to the Wazuh management server for processing. First, we will need to install the auditdpackage and an auditdplugin. This may alread Documented artifact: ## First rule - delete all -D ## Increase the buffers to survive stress events. ## Make this bigger for busy systems -b 8192 ## This determine how long to wait in burst of events --backlog_wait_time 0 ## Set failure mode to syslog -f 1 -a exit,always -F arch=b64 -F euid=0 -S execve -k audit-wazuh-c

### 7. Auditing Commands on Linux with Wazuh (command 2)

Wazuh utilises the auditd package that can be installed on Wazuh agents running on Debian/Ubuntu and CentOS operating systems. In this task, we will be using auditdon a Ubuntu system. Auditdmonitors the system for certain actions and events and will write this to a log file. We can then use the log collector module on a Wazuh agent to read this log file and send it to the Wazuh management server for processing. First, we will need to install the auditdpackage and an auditdplugin. This may alread Documented artifact: /var/log/audit/audit.log audit

### 8. Wazuh API

Using Our Own Client The Wazuh management server features a rich and extensive API to allow the Wazuh management server to be interacted with using the command line. Because the Wazuh management server requires authentication, we must first authenticate our client. In this task, we will be using a Linux machine with the curl tool installed to interact with the Wazuh management server API. First, we will need to authenticate ourselves by providing a valid set of credentials to the authentication Documented artifact: { "data": { "title": "Wazuh API", "api_version": "4.0.0", "revision": 4000, "license_name": "GPL 2.0", "license_url": "https://github.com/wazuh/wazuh/blob/master/LICENSE", "hostname": "wazuh-master", "timestamp": "2021-10-25T07:05:00+0000" }, "error": 0 }

### 9. Wazuh API (command 2)

Using Our Own Client The Wazuh management server features a rich and extensive API to allow the Wazuh management server to be interacted with using the command line. Because the Wazuh management server requires authentication, we must first authenticate our client. In this task, we will be using a Linux machine with the curl tool installed to interact with the Wazuh management server API. First, we will need to authenticate ourselves by providing a valid set of credentials to the authentication Documented artifact: { "data": { "affected_items": [ { "wazuh-agentlessd": "running", "wazuh-analysisd": "running", "wazuh-authd": "running", "wazuh-csyslogd": "running", "wazuh-dbd": "stopped", "wazuh-monitord": "running", "wazuh-execd": "running", "wazuh-integratord": "running", "wazuh-logcollector": "running", "wazuh-maild": "running", "wazuh-remoted": "running", "wazuh-reportd": "stopped", "wazuh-syscheckd": "running", "wazuh-clusterd": "running", "wazuh-modulesd": "running", "wazuh-db": "ru

### 10. Wazuh API (command 3)

Using Our Own Client The Wazuh management server features a rich and extensive API to allow the Wazuh management server to be interacted with using the command line. Because the Wazuh management server requires authentication, we must first authenticate our client. In this task, we will be using a Linux machine with the curl tool installed to interact with the Wazuh management server API. First, we will need to authenticate ourselves by providing a valid set of credentials to the authentication Documented artifact: { "data": { "affected_items": [ { "node_name": "worker2", "status": "active", "manager": "wazuh-worker2", "version": "Wazuh v3.13.1", "id": "001", "name": "wazuh-agent1" } ], "total_affected_items": 9, "total_failed_items": 0, "failed_items": [] }, "message": "All selected agents information was returned", "error": 0 }

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
