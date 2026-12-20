# cyber defenders gitthegate lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BD110C12AFD053D`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_gitthegate_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_gitthegate_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

GitTheGate Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Medium Tools Used:

## Concept

GitTheGate Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Medium Tools Used:

## Objective

Reproduce the documented solution for cyber defenders gitthegate lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ELK
- UTC)
- {target_ip} (time is in UTC)
- {target_ip}. Using the following filter:

## Tools

netcat, file, git

## Phases

### analysis: ELK

Summary: This lab involved investigating a brute-force and remote code execution (RCE) attack targeting an Elastic Stack deployment. The purpose of this lab is to test your knowledge on Elk, it requires you to run a bunch of different queries covering multiple operating systems and indexes. In all honesty, I didn’t find it that enjoyable, however, it was great practice Scenario: Overnight we've had an attack on our network, we have two devices in the cloud and it appears both have been compromis

**Expected:** _id : "GDQOB3IBwJHf9VOW-r0Y"
...
ip : {target_ip} AND @timestamp >= "2020-05-06T00:00:00.000Z" and
@timestamp = "2020-05-11T00:00:00.000Z" and @timestamp = "2020-05-11T00:00:00.000Z"
and @timestamp = "2020-05-08T00:00:00.000Z" and @timestamp = "2020-05-12T00:00:00.000Z" and @timestamp = "2020-05-12T00:00:00.000Z" and @timestamp = "2020-05-12T00:00:00.000Z" AND @timestamp <= "2020-05-
12T23:59:59.999Z" AND host : "elastic-elastic-elastic.org"

### analysis: UTC)

The following query hunts for failed authentication attempts on the 15 th of May at 10:44 pm, make sure to be in the auditbeat index: • Answer: deploy According to the logs, which vulnerable version of Kibana was identified as running in the stack? If you inspect any of the logs, you can find the agent.version number: Answer: 7.6.2 Using current data in the auditbeat index, what is the name of the elasticsearch node? (one word) If you visualise the host.hostname.keyword field, you can see a host

**Expected:** @timestamp >= "2020-05-15T22:44:00.000Z" and @timestamp = "2020-05-14T00:00:00.000Z" and @timestamp <= "2020-05-
14T23:59:59.999Z" AND event.category : "authentication" AND
event.outcome : "failure"

### analysis: {target_ip} (time is in UTC)

Using the following query: • We can find all traffic associated with {target_ip} on the 13 th and 14 th of May. If you visualise the client.bytes field, and sum it, you can find the total number of bytes received by {target_ip}: Answer: 492,919 What username did they crack? The following query looks for failed authentication attempts: • If you visualise the user.name field, we can see a lot of failed authentication attempts to multiple users: The last failed authentication occurred on the

**Expected:** @timestamp >= "2020-05-13T00:00:00.000Z" and @timestamp <= "2020-05-
14T23:59:59.999Z" AND client.ip : {target_ip}
...
event.category : "authentication" AND event.outcome : "failure"
...
event.category : "authentication" AND event.outcome : "success" AND
source.ip : {target_ip}
...
event.category : "authentication" AND event.outcome : "failure" AND
host.hostname : "sshbox"

**Fallback:** If you investigate this IP further, we can see that it made 608 failed authentication attempts, all targeting the user “johnny”.

### analysis: {target_ip}. Using the following filter:

• We can see a successful authentication from {target_ip} at 11:50:13: Answer: 11:50:13 What tool did the attacker use to get the exploit onto the machine? I used the following query to look for process creation events: • at 12:45:32, we can see Git being used to download a file called CVE-2019-7609.git: CVE-2019-7609 is an arbitrary code execution vulnerability in Kibana. Answer: git Shortly after getting the exploit on the machine, the attacker used vim to create a file. What is the name o

**Expected:** event.category : "authentication" AND event.outcome : "success" AND
host.hostname : "sshbox"
...
host.hostname : "sshbox" AND process.name : *
...
host.hostname : "sshbox" AND process.name : "vim"
...
host.hostname : "sshbox" AND process.name : *
...
host.hostname : "sshbox" AND *CVE-2019-7609-kibana-rce.py*

### analysis: 8888. If you view these logs, we can see the server IP is {target_ip}:

Answer: {target_ip} Identifying new users is vital to uncovering unauthorized access. What was the name of the user they created? Using the following query, we can hunt for user creation events: • Here we can find a new user called “Thanks4Playing” being created on the elkstack machine: Answer: Thanks4Playing

**Expected:** process.name : "useradd"

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_gitthegate_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_gitthegate_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
