---
id: challenge-sighunt-f5bacf
name: SigHunt
description: Scenario You are hired as a Detection Engineer for your organization. During your first week, a ransomware incident has just concluded, and the Incident Responders of your organization have successfully mitigated the threat. With their collective effort, the Incident Response (IR) Team provided the IOCs based on their investigation. Your task is to create Sigma rules to improve the detection capabilities of your organization and prevent future incidents similar to this. Indicators of Compromise Based on the given incident report, the Incident Responders discovered the following attack chain: E
category: misc
triggers: [sighunt, general, tryhackme]
tools: [curl, netcat, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-4e10e3ae2223
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SigHunt

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-4e10e3ae2223.json` (`TECH-16717DF076493FAE`)
**Source validation:** `imported`

## When to use

- SigHunt
- general
- TryHackMe

## Steps

### 1. Question 1 - What is the Challenge #1 flag?

In here, we can modify the Sigma rule to improve the detection: This Sigma rule will search: 1. EventID is equal to 1 2. Image (Binary/executable) name is ends with mshta.exe 3. The ParentImage (Binary/executable) name is ends with chrome.exe Now we can run the Sigma rule: Documented artifact: title: #Title of your rule id: #Universally Unique Identifier (UUID) Generate one from https://www.uuidgenerator.net status: #stage of your rule testing description: #Details about the detection intensions of the rule. author: #Who wrote the rule. date: #When was the rule written. modified: #When was it updated logsource: product: windows service: sysmon detection: selection: EventID: - 1 Image|endswith: - 'mshta.exe' #Search identifiers for the detection. Refer to the required fields provided in the task. ParentImage|endswith: - 'chrome.exe' condition: selection #Action to be taken. Can use condition operators such as OR, AND, NOT, fields: #List of associated fields that are important for the de

### 2. Question 2 - What is the Challenge #2 flag?

Again, create a Sigma rule: This Sigma rule will search: 1. EventID is equal to 1 2. Image (Binary/executable) name is ends with certutil.exe 3. The executed CommandLine contains certutil and -urlcache and -split and -f Documented artifact: title: #Title of your rule id: #Universally Unique Identifier (UUID) Generate one from https://www.uuidgenerator.net status: #stage of your rule testing description: #Details about the detection intensions of the rule. author: #Who wrote the rule. date: #When was the rule written. modified: #When was it updated logsource: product: windows service: sysmon detection: selection: EventID: - 1 #Search identifiers for the detection. Refer to the required fields provided in the task. Image|endswith: - 'certutil.exe' CommandLine|contains|all: - 'certutil' - '-urlcache' - '-split' - '-f' condition: selection #Action to be taken. Can use condition operators such as OR, AND, NOT, fields: #List of associated fields that are important for the detection falseposi

### 3. Question 3 - What is the Challenge #3 flag?

This Sigma rule will search: Selection 1: 1. EventID is equal to 1 2. Image (Binary/executable) name is ends with nc.exe 3. The executed CommandLine contains -e (It has spaces) Or* Selection 2: 1. File Hash matches the given MD5, SHA256, and IMPHASH hash value Documented artifact: title: #Title of your rule id: #Universally Unique Identifier (UUID) Generate one from https://www.uuidgenerator.net status: #stage of your rule testing description: #Details about the detection intensions of the rule. author: #Who wrote the rule. date: #When was the rule written. modified: #When was it updated logsource: product: windows service: sysmon detection: selection1: EventID: - 1 #Search identifiers for the detection. Refer to the required fields provided in the task. Image|endswith: - 'nc.exe' CommandLine|contains|all: - ' -e ' selection2: Hashes|contains|all: - 'MD5=523613A7B9DFA398CBD5EBD2DD0F4F38' - 'SHA256=3E59379F585EBF0BECB6B4E06D0FBBF806DE28A4BB256E837B4555F1B4245571' - 'IMPHASH=567531F08180

### 4. Question 4 - What is the Challenge #4 flag?

This Sigma rule will search: 1. EventID is equal to 1 2. Image (Binary/executable) name is ends with powershell.exe 3. The executed CommandLine contains PowerUp and Invoke-AllChecks Documented artifact: title: #Title of your rule id: #Universally Unique Identifier (UUID) Generate one from https://www.uuidgenerator.net status: #stage of your rule testing description: #Details about the detection intensions of the rule. author: #Who wrote the rule. date: #When was the rule written. modified: #When was it updated logsource: product: windows service: sysmon detection: selection: EventID: - 1 #Search identifiers for the detection. Refer to the required fields provided in the task. Image|endswith: - 'powershell.exe' CommandLine|contains|all: - 'PowerUp' - 'Invoke-AllChecks' condition: selection #Action to be taken. Can use condition operators such as OR, AND, NOT, fields: #List of associated fields that are important for the detection falsepositives: #Any possible false positives that could 

### 5. Question 5 - What is the Challenge #5 flag?

This Sigma rule will search: 1. EventID is equal to 1 2. Image (Binary/executable) name is ends with sc.exe 3. The executed CommandLine contains config and binPath= (They have spaces) Documented artifact: title: #Title of your rule id: #Universally Unique Identifier (UUID) Generate one from https://www.uuidgenerator.net status: #stage of your rule testing description: #Details about the detection intensions of the rule. author: #Who wrote the rule. date: #When was the rule written. modified: #When was it updated logsource: product: windows service: sysmon detection: selection: EventID: - 1 #Search identifiers for the detection. Refer to the required fields provided in the task. Image|endswith: - 'sc.exe' CommandLine|contains|all: - ' config ' - ' binPath= ' condition: selection #Action to be taken. Can use condition operators such as OR, AND, NOT, fields: #List of associated fields that are important for the detection falsepositives: #Any possible false positives that could trigger the

### 6. Question 6 - What is the Challenge #6 flag?

This Sigma rule will search: 1. EventID is equal to 1 2. Image (Binary/executable) name is ends with reg.exe 3. The executed CommandLine contains add and RunOnce (it has spaces) Documented artifact: title: #Title of your rule id: #Universally Unique Identifier (UUID) Generate one from https://www.uuidgenerator.net status: #stage of your rule testing description: #Details about the detection intensions of the rule. author: #Who wrote the rule. date: #When was the rule written. modified: #When was it updated logsource: product: windows service: sysmon detection: selection: EventID: - 1 #Search identifiers for the detection. Refer to the required fields provided in the task. Image|endswith: - 'reg.exe' CommandLine|contains|all: - ' add ' - 'RunOnce' condition: selection #Action to be taken. Can use condition operators such as OR, AND, NOT, fields: #List of associated fields that are important for the detection falsepositives: #Any possible false positives that could trigger the rule. leve

### 7. Question 7 -What is the Challenge #7 flag?

This Sigma rule will search: 1. EventID is equal to 1 2. Image (Binary/executable) name is ends with 7z.exe 3. The executed CommandLine contains a and -p (They have spaces) Documented artifact: title: #Title of your rule id: #Universally Unique Identifier (UUID) Generate one from https://www.uuidgenerator.net status: #stage of your rule testing description: #Details about the detection intensions of the rule. author: #Who wrote the rule. date: #When was the rule written. modified: #When was it updated logsource: product: windows service: sysmon detection: selection: EventID: - 1 #Search identifiers for the detection. Refer to the required fields provided in the task. Image|endswith: - '7z.exe' CommandLine|contains|all: - ' a ' - ' -p' condition: selection #Action to be taken. Can use condition operators such as OR, AND, NOT, fields: #List of associated fields that are important for the detection falsepositives: #Any possible false positives that could trigger the rule. level: medium #S

### 8. Question 8 -What is the Challenge #8 flag?

This Sigma rule will search: 1. EventID is equal to 1 2. Image (Binary/executable) name is ends with curl.exe 3. The executed CommandLine contains -d (it has spaces) Documented artifact: title: #Title of your rule id: #Universally Unique Identifier (UUID) Generate one from https://www.uuidgenerator.net status: #stage of your rule testing description: #Details about the detection intensions of the rule. author: #Who wrote the rule. date: #When was the rule written. modified: #When was it updated logsource: product: windows service: sysmon detection: selection: EventID: - 1 #Search identifiers for the detection. Refer to the required fields provided in the task. Image|endswith: - 'curl.exe' CommandLine|contains|all: - ' -d ' condition: selection #Action to be taken. Can use condition operators such as OR, AND, NOT, fields: #List of associated fields that are important for the detection falsepositives: #Any possible false positives that could trigger the rule. level: medium #Severity leve

### 9. Question 9 -What is the Challenge #9 flag?

This Sigma rule will search: 1. EventID is equal to 11 2. The TargetFilename contains .huntme Documented artifact: title: #Title of your rule id: #Universally Unique Identifier (UUID) Generate one from https://www.uuidgenerator.net status: #stage of your rule testing description: #Details about the detection intensions of the rule. author: #Who wrote the rule. date: #When was the rule written. modified: #When was it updated logsource: product: windows service: sysmon detection: selection: EventID: - 11 #Search identifiers for the detection. Refer to the required fields provided in the task. TargetFilename|contains|all: - '*.huntme' condition: selection #Action to be taken. Can use condition operators such as OR, AND, NOT, fields: #List of associated fields that are important for the detection falsepositives: #Any possible false positives that could trigger the rule. level: medium #Severity level of the detection rule. tags: #Associated TTPs from MITRE ATT&CK - attack.credential_access 

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
