---
id: challenge-intro-to-threat-emulation-962f7f
name: Intro to Threat Emulation
description: A look into threat emulation practices as a means of cyber security assessment.
category: misc
triggers: [intro to threat emulation, networking, unknown, intro, threat, emulation]
tools: [file, smbclient]
artifacts: [.pdf, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-22b4151c91b6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Intro to Threat Emulation

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-22b4151c91b6.json` (`TECH-4BD1311F64773E2B`)
**Source validation:** `imported`

## When to use

- Intro to Threat Emulation
- networking
- Unknown

## Steps

### 1. **4.2. Implementation of TTP**

This is where the deployment of actual TTPs happens. In our case scenario, an Initial Access payload for FIN7 would be created and obfuscated using an RTF document, delivered through a spear phishing email. The lures used by attackers such as FIN7 tend to be convincing using DOCX and RTF files with malicious Windows Shortcut File (.LNK) embedded. A code snippet demonstrating this execution based on the CTID FIN7 Emulation plan would look as follows: Malicious File Execution: T1204.002 Documented artifact: # Copy 2-list.rtf to Desktop on hotelmanager. sudo smbclient -U '\' ///C$ -c "put fin7/Resources/Step1/SQLRat/2-list.rtf Users\\.\\Desktop\\2-list.rtf" #Provide password when prompted. #Login to victim workstation as xfreerdp +clipboard /u:"@" /p:"" /v:

### 2. **4.3. Detections & Mitigations**

Since emulation is a cross-team and collaborative endeavour, the defence team must find ways to detect and mitigate against emulated TTPs. Depending on the organisational setup, the SOC would use standard cyber security tools to collect, correlate and analyse TTP behaviour and logs for detection. MITRE provides a list of mitigation efforts for the adversarial TTPs, and this can be provided as recommendations and implemented as part of the emulation. In our case, we can look at the Malicious File Documented artifact: ## Instructions There are **two** rounds, each round comprising of **three** questions related to a specific attack strategy that is being implemented. You have an option to utilize a **Special Ability Play** that will have more impact and help complete the exercise quicker. ## Assuming you're emulating Carbon Spider, what will you use to achieve Execution Techniques? https://www.virustotal.com/gui/file/8279ce0eb52a9f5b5ab02322d1bb7cc9cb5b242b7359c3d4d754687069fcb7b8/commun

### 3. 6. Document & Report Findings

Once results have been obtained, the teams must document and report the findings. Documentation provides empirical evidence to demonstrate the cyber security effectiveness of the process. Reporting should cover the exercise procedures, as outlined in the emulation plan and what was executed, the impact faced and recommendations that would be offered to avert the threat. Answer the questions below Click the View Site button at the top of the task to launch the static site. What is flag three obta Documented artifact: https://github.com/center-for-threat-informed-defense/adversary_emulation_library/blob/master/fin7/yara-rules/pillowmint.txt https://attack.mitre.org/groups/G0125/ https://www.volexity.com/blog/2021/03/02/active-exploitation-of-microsoft-exchange-zero-day-vulnerabilities/

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
