# Intro to Threat Emulation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4BD1311F64773E2B`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Intro to Threat Emulation.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20to%20Threat%20Emulation.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

A look into threat emulation practices as a means of cyber security assessment.

## Concept

Threat emulation would be seen to have several key characteristics which line up well with the Pyramid of Pain. For more information on the Pyramid, check out the linked room. The concepts include the following: Real-world threats: The MITRE ATT&CK framework and cyber threat intelligence are common information sources to ensure threat TTPs are based on actual breaches, APTs and campaigns. Behaviour-focused: The execution of TTPs during an emulation exercise aims to tune defences based on behaviours and not signatures, thus adapting to the elements of the Pyramid. Transparency: Disclosure of activities between the Red and Blue teams during execution ensures that the security posture is improv

## Objective

Understand what Threat Emulation is. Identify various frameworks used in Threat Emulation. Understand how to plan, execute and report emulation exercises.

## Prerequisites

- Before embarking on this room, it is highly recommended to review the rooms in the following modules: Cyber Defence Frameworks. Cyber Threat Intelligence. Answer the questions below Let's get into emulation. Completed

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 4.2. Implementation of TTP
- 4.3. Detections & Mitigations
- 6. Document & Report Findings

## Tools

file, smbclient

## Phases

### analysis: **4.2. Implementation of TTP**

This is where the deployment of actual TTPs happens. In our case scenario, an Initial Access payload for FIN7 would be created and obfuscated using an RTF document, delivered through a spear phishing email. The lures used by attackers such as FIN7 tend to be convincing using DOCX and RTF files with malicious Windows Shortcut File (.LNK) embedded. A code snippet demonstrating this execution based on the CTID FIN7 Emulation plan would look as follows: Malicious File Execution: T1204.002

Documented artifact:
# Copy 2-list.rtf to  Desktop on hotelmanager.
sudo smbclient -U '\' ///C$ -c "put fin7/Resources/Step1/SQLRat/2-list.rtf Users\\.\\Desktop\\2-list.rtf"

#Provide  password when prompted.

#Login to victim workstation as 
xfreerdp +clipboard /u:"@" /p:"" /v:

### analysis: **4.3. Detections & Mitigations**

Since emulation is a cross-team and collaborative endeavour, the defence team must find ways to detect and mitigate against emulated TTPs. Depending on the organisational setup, the SOC would use standard cyber security tools to collect, correlate and analyse TTP behaviour and logs for detection. MITRE provides a list of mitigation efforts for the adversarial TTPs, and this can be provided as recommendations and implemented as part of the emulation. In our case, we can look at the Malicious File

Documented artifact:
## Instructions

There are **two** rounds, each round comprising of **three** questions related to a specific attack strategy that is being implemented. You have an option to utilize a **Special Ability Play** that will have more impact and help complete the exercise quicker.

## Assuming you're emulating Carbon Spider, what will you use to achieve Execution Techniques?

https://www.virustotal.com/gui/file/8279ce0eb52a9f5b5ab02322d1bb7cc9cb5b242b7359c3d4d754687069fcb7b8/community

https://www.crowdstrike.com/blog/carbon-spider-embraces-big-game-hunting-part-1/

https://attack.mitre.org/software/S0517/

<REDACTED_FLAG>

## Assuming you're emulating Reaper, what will you use to achieve Initial Access Techniques?

https://attack.mitre.org/software/S0213/

https://attack.mitre.org/groups/G0067/

https://www2.fireeye.com/rs/848-DID-242/images/rpt_APT37.pdf

<REDACTED_FLAG>

### analysis: 6. Document & Report Findings

Once results have been obtained, the teams must document and report the findings. Documentation provides empirical evidence to demonstrate the cyber security effectiveness of the process. Reporting should cover the exercise procedures, as outlined in the emulation plan and what was executed, the impact faced and recommendations that would be offered to avert the threat. Answer the questions below Click the View Site button at the top of the task to launch the static site. What is flag three obta

Documented artifact:
https://github.com/center-for-threat-informed-defense/adversary_emulation_library/blob/master/fin7/yara-rules/pillowmint.txt

https://attack.mitre.org/groups/G0125/

https://www.volexity.com/blog/2021/03/02/active-exploitation-of-microsoft-exchange-zero-day-vulnerabilities/

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Intro to Threat Emulation.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20to%20Threat%20Emulation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
