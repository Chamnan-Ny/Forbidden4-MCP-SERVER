# cyber defenders hammered lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7C49FCCD041C58E5`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_hammered_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_hammered_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Hammered Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Linux Command Line Tools Summary: This challenge involved investigating a series of logs generated from an Ubuntu webserver honeypot. The only tools required were bash commands, such as grep, cut, etc. I found this enjoyable, and relatively easy. If you are familiar with bash and Unix logs, then this lab provides great practice. Scenario: This challenge takes you into virtual systems and confusing log data. In this challenge, as a SOC Analyst figure out what happened to this webserver honeypot using the logs from a possibly compromised server. Which service did the attackers use to gain access to the system? Within Linux distributions, the auth.log file stores records of authorisation and authentication attempts on the system. To effectively filter this log, we can use the following command:

## Concept

Hammered Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Linux Command Line Tools Summary: This challenge involved investigating a series of logs generated from an Ubuntu webserver honeypot. The only tools required were bash commands, such as grep, cut, etc. I found this enjoyable, and relatively easy. If you are familiar with bash and Unix logs, then this lab provides great practice. Scenario: This challenge takes you into virtual systems and confusing log data. In this challenge, as a SOC Analyst figure out what happened to this webserver honeypot using the logs from a possibly compromised server. Which service did the attackers use to gain access to the system? Within Linux distributions, the auth.log file stores records of authorisation and authentication attempts on the system. To effectively filter this log, we can use the following command:

## Objective

Reproduce the documented solution for cyber defenders hammered lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HH:MM:SS AM
- 26 at 04:43:15?

## Tools

nmap, strings, file, exiftool

## Phases

### analysis: HH:MM:SS AM

If we grep for successful authentications and the threat actors IP, we can find the last time the threat actor logged in: - Unfortunately, auth.log doesn’t show the year a log was generated. We can use exiftool to find the last modification date, and assume that this log was generated on the same year: - Answer: 2010-04-19 05:56 The database showed two warning messages. Please provide the most critical and potentially dangerous one. The daemon.log file stores messages from system and application

```bash
exiftool auth.log
```

**Expected:** grep -i "accepted password" auth.log | grep {target_ip}
...
grep -i "sql" daemon.log | grep -i "warning"

### analysis: 26 at 04:43:15?

On Ubuntu, the useradd command is used to create new user accounts. This action is logged in the auth.log file, enabling us to query the useradd events by using grep: - We can see that only one user was created on April 26 at 04:43:15 called wind3str0y. Answer: wind3str0y Few attackers were using a proxy to run their scans. What is the corresponding user-agent used by this proxy? Recall earlier how we discussed that the www-access.log stores all requests proceeded by the web server. Using the fo

```bash
cat www-access.log | cut -d ' ' -f12 | sort | uniq -c | sort -nr
```

**Expected:** grep -i useradd auth.log

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_hammered_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_hammered_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
