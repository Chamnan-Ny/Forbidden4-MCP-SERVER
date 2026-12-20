# cyber defenders bluesky ransomware lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EBA5DF0A99104119`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_bluesky_ransomware_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_bluesky_ransomware_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

BlueSky Ransomware Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, Zui, Event Log Explorer, CyberChef, VirusTotal Summary: This lab involved investigating a host that was compromised with BlueSky ransomware. The primary tools used were Wireshark, CyberChef, and VirusTotal. I found this lab to be really enjoyable, and highly recommend it for those practicing network forensics. Scenario: A high-profile corporation that manages critical data and services across diverse industries has reported a significant security incident. Recently, their network has been impacted by a suspected ransomware attack. Key files have been encrypted, causing disruptions and raising concerns about potential data compromise. Early signs point to the involvement of a sophisticated threat actor. Your task is to analyze the evidence provided to uncover the attacker’

## Concept

BlueSky Ransomware Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, Zui, Event Log Explorer, CyberChef, VirusTotal Summary: This lab involved investigating a host that was compromised with BlueSky ransomware. The primary tools used were Wireshark, CyberChef, and VirusTotal. I found this lab to be really enjoyable, and highly recommend it for those practicing network forensics. Scenario: A high-profile corporation that manages critical data and services across diverse industries has reported a significant security incident. Recently, their network has been impacted by a suspected ransomware attack. Key files have been encrypted, causing disruptions and raising concerns about potential data compromise. Early signs point to the involvement of a sophisticated threat actor. Your task is to analyze the evidence provided to uncover the attacker’

## Objective

Reproduce the documented solution for cyber defenders bluesky ransomware lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

## Tools

python, file, wireshark, cyberchef

## Phases

### analysis: AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

AAAAAAAAAAAAAAAA>>%TEMP%\SBjzH.b64'” The command in the above image uses xp_cmdshell to write Base64 encoded text to a file called SBjzH.b64 within the Temp directory. If you decode this string, we can see that it is a PE (Executable file): Answer: xp_cmdshell Process injection is often used by attackers to escalate privileges within a system. What process did the attacker inject the C2 into to gain administrative privileges? To see what process that attacker injected, we can parse the provided

**Expected:** (http) && (http.request.method==GET) && (ip.src_host=={target_ip})
...
(http) && (http.request.method==GET) && (ip.src_host=={target_ip})

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_bluesky_ransomware_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_bluesky_ransomware_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
