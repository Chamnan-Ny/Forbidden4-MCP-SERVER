# brutus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-958D2E2DB705D441`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/brutus.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/brutus.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Brutus Platform: HackTheBox Category: Sherlock Difficulty: Very Easy Tools Used: awk, sed, sort, uniq, last, grep Summary: This was my first ever HackTheBox experience, and I have to say, I am quite surprised. I find that the difficulty of very easy is inaccurate, it’s very easy for those familiar with bash, however, people who aren’t familiar with bash will certainly find this difficult. Overall, I really enjoyed this Sherlock, it requires a lot of bash magic to cut down the results and find what you are looking for, but that’s the fun of it. Mar 6, 2024, Mar 6, 06:31:31 - 2024, Mar 6, 2024, Mar 6, 2024, Start of brute 06:32:44 – 06:34:18 – 06:37:34 – force attack New User Threat actor from session 37 ‘cyberjunkie logs in as {target_ip} of user root ’ is created ‘cyberjunkie’ Mar 6, Mar 6, 2024, Mar 6, 2024, Mar 6, 2024, 06:32:45 – 06:37:24 – 2024, 06:31:42 – Threat actor Session 37 06:

## Concept

Brutus Platform: HackTheBox Category: Sherlock Difficulty: Very Easy Tools Used: awk, sed, sort, uniq, last, grep Summary: This was my first ever HackTheBox experience, and I have to say, I am quite surprised. I find that the difficulty of very easy is inaccurate, it’s very easy for those familiar with bash, however, people who aren’t familiar with bash will certainly find this difficult. Overall, I really enjoyed this Sherlock, it requires a lot of bash magic to cut down the results and find what you are looking for, but that’s the fun of it. Mar 6, 2024, Mar 6, 06:31:31 - 2024, Mar 6, 2024, Mar 6, 2024, Start of brute 06:32:44 – 06:34:18 – 06:37:34 – force attack New User Threat actor from session 37 ‘cyberjunkie logs in as {target_ip} of user root ’ is created ‘cyberjunkie’ Mar 6, Mar 6, 2024, Mar 6, 2024, Mar 6, 2024, 06:32:45 – 06:37:24 – 2024, 06:31:42 – Threat actor Session 37 06:

## Objective

Reproduce the documented solution for brutus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CRON

## Tools

curl, python, file, sherlock

## Phases

### analysis: CRON

: Cron jobs being executed. • systemd-logind : Manages user logins and sessions. • sudo : Tracks usage of the sudo command. groupadd : New group creation. • • usermod : Modifications to existing user accounts. • systemd : Generic system activity. useradd : New user created. • passwd : <REDACTED_SECRET> change. • • chfn : Change user information. Given this information, let’s start looking for failed authentication attempts that occur in quick succession: • As you can see, there are 48 failed SSH authenti

**Expected:** grep "authentication failure" auth.log
...
grep "authentication failure" auth.log | awk '{print $14}' | sort | uniq -c
...
grep "Accepted password" auth.log
...
TZ=utc last -f wtmp
...
TZ=UTC python3 utmp.py wtmp | grep "root" | grep "{target_ip}"
...
grep "New session" auth.log
...
grep "useradd" auth.log
...
grep "Removed session 37" auth.log
...
grep "cyberjunkie" auth.log

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/brutus.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/brutus.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
