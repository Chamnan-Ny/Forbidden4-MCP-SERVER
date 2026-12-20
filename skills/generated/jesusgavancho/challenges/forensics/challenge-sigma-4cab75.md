---
id: challenge-sigma-4cab75
name: Sigma
description: Introduction Detection engineering is an important role and task for a security analyst. It involves developing processes that will guide you as an analyst to identify threats before they cause any harm to an environment through the use of rules. This room will introduce you to Sigma, an open-source generic signature language used to write detection rules applicable across different SIEM backends. Learning Objectives Introduction to the Sigma rule language. Learn about Sigma Rule writing syntax and conversion to various SIEM query languages. Navigate through writing rules for various detection
category: forensics
triggers: [sigma, log_analysis, unknown]
tools: [netcat, python, strings, file]
artifacts: [.yml]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-0592b140cef6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Sigma

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-0592b140cef6.json` (`TECH-133AC9A4CE2B72F1`)
**Source validation:** `imported`

## When to use

- Sigma
- log_analysis
- Unknown

## Steps

### 1. Sigma Syntax

Let us use an example of a WMI Event Subscription rule to define the different syntax elements. Download the attached task file, and open it in a text editor to go through this room's rule syntax and rule writing sections. Title: Names the rule based on what it is supposed to detect. This should be short and clear. ID: A globally unique identifier mainly used by the developers of Sigma to maintain the order of identification for the rules submitted to the public repository, found in UUID format. Documented artifact: title: WMI Event Subscription id: 0f06a3a5-6a09-413f-8743-e6cf35561297 status: test description: Detects creation of WMI event subscription persistence method.

### 2. Sigma Syntax (command 2)

Let us use an example of a WMI Event Subscription rule to define the different syntax elements. Download the attached task file, and open it in a text editor to go through this room's rule syntax and rule writing sections. Title: Names the rule based on what it is supposed to detect. This should be short and clear. ID: A globally unique identifier mainly used by the developers of Sigma to maintain the order of identification for the rules submitted to the public repository, found in UUID format. Documented artifact: logsource: product: windows category: wmi_event

### 3. Sigma Syntax (command 3)

Let us use an example of a WMI Event Subscription rule to define the different syntax elements. Download the attached task file, and open it in a text editor to go through this room's rule syntax and rule writing sections. Title: Names the rule based on what it is supposed to detect. This should be short and clear. ID: A globally unique identifier mainly used by the developers of Sigma to maintain the order of identification for the rules submitted to the public repository, found in UUID format. Documented artifact: detection: selection: EventID: # This shows the search identifier value - 19 # This shows the search's list value - 20 - 21 condition: selection

### 4. Search Identifiers and Condition Expressions

As mentioned earlier, the detection section of the rule describes what you intend to search for within the log data and how the selection and filters are to be evaluated. The definition of the search identifiers can comprise two data structures - lists and maps - which dictate the order in which the detection would be processed. When the identifiers are provided using lists, they will be presented using strings linked with a logical 'OR' operation. Mainly, they will be listed using hyphens (-). Documented artifact: detection: selection: HostApplication|contains: - 'powercat' - 'powercat.ps1' condition: selection

**Expected:** shows how maps and lists can be used together when developing detections.

### 5. Search Identifiers and Condition Expressions (command 2)

As mentioned earlier, the detection section of the rule describes what you intend to search for within the log data and how the selection and filters are to be evaluated. The definition of the search identifiers can comprise two data structures - lists and maps - which dictate the order in which the detection would be processed. When the identifiers are provided using lists, they will be presented using strings linked with a logical 'OR' operation. Mainly, they will be listed using hyphens (-). Documented artifact: detection: selection: Image|endswith: - '/rm' # covers /rmdir as well - '/shred' CommandLine|contains: - '/var/log' - '/var/spool/mail' condition: selection

**Expected:** shows how maps and lists can be used together when developing detections.

### 6. Search Identifiers and Condition Expressions (command 3)

As mentioned earlier, the detection section of the rule describes what you intend to search for within the log data and how the selection and filters are to be evaluated. The definition of the search identifiers can comprise two data structures - lists and maps - which dictate the order in which the detection would be processed. When the identifiers are provided using lists, they will be presented using strings linked with a logical 'OR' operation. Mainly, they will be listed using hyphens (-). Documented artifact: detection: tools: - 'scp' - 'rsync' - 'sftp' filter: - '@' - ':' condition: tools and filter

**Expected:** shows how maps and lists can be used together when developing detections.

### 7. Step 2: Rule Identification

We can start building our rule by filling in the Title and Description sections, given the information that we are looking for an AnyDesk remote tool installation. Let us also set the status as experimental , as this rule will be tested internally. Process_Creation_AnyDesk_Installation.yml Documented artifact: title: AnyDesk Installation status: experimental description: AnyDesk Remote Desktop installation can be used by attacker to gain remote access.

### 8. Step 3: Log Source

As indicated from our intel, Windows devices would be our targetted device. Windows Eventlog and Sysmon provide events such as process creation and file creation. Our case focuses on the creation of an installation process, thus listing our logsource category as process_creation. Process_Creation_AnyDesk_Installation.yml Documented artifact: logsource: category: process_creation product: windows

### 9. Step 4: Detection Description

The detection section of our rule is the essential part. The information derived from the intel will define what we need to detect within our environment. For the AnyDesk installation, we noted the installation commands that would be used by the adversary that contains the strings: install, and start-with-win. We can therefore write our search identifiers as below with the modifiers contains and all to indicate that the rule will match all those values. Additionally, we can include searching for Documented artifact: detection: selection: CommandLine|contains|all: - '--install' - '--start-with-win' CurrentDirectory|contains: - 'C:\ProgramData\AnyDesk.exe' condition: selection

### 10. Step 5: Rule Metadata

After adding the required and vital bits to our rule, we can add other helpful information under level, tags, references and false positives. We can reference the MITRE ATT&CK Command and Control tactic and its corresponding T1219 technique for tags. With this, we have our rule, which we can now convert to the SIEM query of our choice and test the detection. Process_Creation_AnyDesk_Installation.yml Documented artifact: falsepositives: - Legitimate deployment of AnyDesk level: high references: - https://twitter.com/TheDFIRReport/status/1423361119926816776?s=20 tags: - attack.command_and_control - attack.t1219

### 11. Sigmac

Sigmac is a Python-written tool that converts Sigma rules by matching the detection log source field values to the appropriate SIEM backend fields. As part of the Sigma repo (Advisable to clone the repo to get the tool and all the available rules published by the Sigma team), this tool allows for quick and easy conversion of Sigma rules from the command line. Below is a snippet of how to use the tool through its help command, and we shall display the basic syntax of using the tool by converting Documented artifact: SecurityNomad@THM:~/Rooms/sigma/sigma/tools# python3.9 sigmac -t es-qs -c tools/config/winlogbeat.yml --backend-option keyword_field=".keyword" --backend-option analyzed_sub_field_name=".security" ../rules/windows/sysmon/sysmon_accessing_winapi_in_powershell_credentials_dumping.yml (winlog.channel.security:"Microsoft\-Windows\-Sysmon\/Operational" AND winlog.event_id.security:("8" OR "10") AND winlog.event_data.SourceImage.keyword:*\\powershell.exe AND winlog.event_data.Targ

**Expected:** SecurityNomad@THM:~# cd /root/Rooms/sigma/sigma/tools/ SecurityNomad@THM:~/Rooms/sigma/sigma/tools# python3.9 sigmac -h usage: sigmac [-h] [--recurse] [--filter FILTER] [--target {chronicle,kibana-ndjson,sumologic,sumologic-cse,es-rule-eql,athena,carbonblack,limacharlie,netwitness,csharp,hawk,opensearch-monitor,powershell,ala-rule,elastalert,sql,xpack-watcher,netwitness-epl,ala,lacework,logiq,qualys,sysmon,arcsight-esm,fireeye-helix,hedera,fortisiem,humio,kibana,mdatp,grep,streamalert,sumologic-

### 12. Sigmac (command 2)

Sigmac is a Python-written tool that converts Sigma rules by matching the detection log source field values to the appropriate SIEM backend fields. As part of the Sigma repo (Advisable to clone the repo to get the tool and all the available rules published by the Sigma team), this tool allows for quick and easy conversion of Sigma rules from the command line. Below is a snippet of how to use the tool through its help command, and we shall display the basic syntax of using the tool by converting Documented artifact: SecurityNomad@THM:~/Rooms/sigma/sigma/tools# python3.9 sigmac -t splunk -c splunk-windows Process_Creation_AnyDesk_Installation.yml (CommandLine="*--install*" CommandLine="*--start-with-win*" (CurrentDirectory="*C:\\ProgramData\\AnyDesk.exe*"))

**Expected:** SecurityNomad@THM:~# cd /root/Rooms/sigma/sigma/tools/ SecurityNomad@THM:~/Rooms/sigma/sigma/tools# python3.9 sigmac -h usage: sigmac [-h] [--recurse] [--filter FILTER] [--target {chronicle,kibana-ndjson,sumologic,sumologic-cse,es-rule-eql,athena,carbonblack,limacharlie,netwitness,csharp,hawk,opensearch-monitor,powershell,ala-rule,elastalert,sql,xpack-watcher,netwitness-epl,ala,lacework,logiq,qualys,sysmon,arcsight-esm,fireeye-helix,hedera,fortisiem,humio,kibana,mdatp,grep,streamalert,sumologic-

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
