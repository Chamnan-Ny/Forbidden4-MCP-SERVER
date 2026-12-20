# cyber defenders confluencerce lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55B50DE04578C6B1`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_confluencerce_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_confluencerce_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

ConfluenceRCE Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: grep, uniq, cut, VirusTotal, Linux Command-Line Tools Summary: This lab involved analysing a Confluence server vulnerable to CVE-2023-22527, a template injection vulnerability that enables an unauthenticated user to achieve Remote Code Execution (RCE) on the host. Exploitation of CVE-2023-22527 was first observed at 09:42 on the 21 st of Feb 2024 when the threat actor executed a Python command that established a reverse shell. This occurred after the threat actor issued several POST requests to the vulnerable endpoint “/template/aui/text-inline.vm”. Once in the environment, multiple files were dropped on the host, including “system.sh” which was responsible for downloading an XMRig cryptominer along with a file titled X-Org, later attributed to the sliver C2 framework. Overall, this was

## Concept

ConfluenceRCE Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: grep, uniq, cut, VirusTotal, Linux Command-Line Tools Summary: This lab involved analysing a Confluence server vulnerable to CVE-2023-22527, a template injection vulnerability that enables an unauthenticated user to achieve Remote Code Execution (RCE) on the host. Exploitation of CVE-2023-22527 was first observed at 09:42 on the 21 st of Feb 2024 when the threat actor executed a Python command that established a reverse shell. This occurred after the threat actor issued several POST requests to the vulnerable endpoint “/template/aui/text-inline.vm”. Once in the environment, multiple files were dropped on the host, including “system.sh” which was responsible for downloading an XMRig cryptominer along with a file titled X-Org, later attributed to the sliver C2 framework. Overall, this was

## Objective

Reproduce the documented solution for cyber defenders confluencerce lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:
- {target_ip} over port 80:

## Tools

curl, python, file

## Phases

### analysis: TLDR:

Examine the conf_access_log.* logs located at /opt/confluence/logs. These logs contain incoming HTTP requests; therefore, I recommend focusing on requests made to unusual URIs. Before we dive into analysis, you first need to extract the triage image, you can do so by executing the following command: • • Within the extracted triage image are Confluence logs, which are located at: • To find login related events, we can run the grep command against this entire directory, searching for the string “l

**Expected:** gunzip uac-ip-172-31-28-111-linux-20240221131433.tar.gz
...
tar -xvf uac-ip-172-31-28-111-linux-20240221131433.tar
...
/var/atlassian/application-data/confluence/logs
...
grep login *
...
grep "text-inline.vm" atlassian-confluence.log.*
...
/opt/confluence/logs
...
grep "/template/aui/text-inline.vm" conf_access_log.* | cut -d " " -
f5,6,7
...
o
...
grep "/template/aui/text-inline.vm" conf_access_log.* | cut -d " " -
f5 | uniq -c
...
/opt/confluence/logs
...
grep "/template/aui/text-inline.vm" conf_access_log.* | cut -d " " -
f1,5,6,7

### analysis: {target_ip} over port 80:

Answer: {target_ip} In your analysis of suspicious network activities, identify the Process ID (PID) of the process responsible for initiating suspicious outbound communications. Navigate to: • This folder contains network logs at the time of collection. We are concerned with the “lsof_- nPli.txt” file as it shows information about running processes and network connections established from said processes: • Here we can see the X-org process communicating with {target_ip} over port 8888: Answ

```bash
cat lsof_-nPli.txt
```

**Expected:** uac_triage_image/live_response/network/

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_confluencerce_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_confluencerce_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
