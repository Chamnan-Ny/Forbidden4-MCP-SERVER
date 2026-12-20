---
id: challenge-splunk-2-54d64a
name: Splunk 2
description: BOTSv2 Dataset: The data included in this app was generated in August of 2017 by members of Splunk's Security Specialist team - Dave Herrald, Ryan Kovar, Steve Brant, Jim Apger, John Stoner, Ken Westin, David Veuve and James Brodsky. They stood up a few lab environments connected to the Internet. Within the environment they had a few Windows endpoints instrumented with the Splunk Universal Forwarder and Splunk Stream. The forwarders were configured with best practices for Windows endpoint monitoring, including a full Microsoft Sysmon deployment and best practices for Windows Event logging. The
category: web
triggers: [splunk 2, xss, unknown, splunk]
tools: [file, john, cyberchef]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-356f306596f4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Splunk 2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-356f306596f4.json` (`TECH-8BCE802A8D42F252`)
**Source validation:** `imported`

## When to use

- Splunk 2
- xss
- Unknown

## Steps

### 1. Dive into the data

In this exercise, you assume the persona of Alice Bluebird, the analyst who successfully assisted Wayne Enterprises and was recommended to Grace Hoppy at Frothly (a beer company) to assist them with their recent issues. What Kinds of Events Do We Have? The SPL (Splunk Search Processing Language) command metadata can be used to search for the same kind of information that is found in the Data Summary, with the bonus of being able to search within a specific index, if desired. All time-values are Documented artifact: | metadata type=sourcetypes index=botsv2 | eval firstTime=strftime(firstTime,"%Y-%m-%d %H:%M:%S") | eval lastTime=strftime(lastTime,"%Y-%m-%d %H:%M:%S") | eval recentTime=strftime(recentTime,"%Y-%m-%d %H:%M:%S") | sort - totalCount

**Expected:** returned in EPOCH time, so to make the output user readable, the eval command should be used to provide more human-friendly formatting.

### 2. 100 series questions

The questions below are from the BOTSv2 dataset, questions 100-104. Some additional questions were added. In this task, we'll attempt to help guide you to each question's answer. Note: The approach outlined in this task is not the only approach to tackle each question. Reading the questions below, the focus is on Amber Turing and her communication with a competitor. Question 1 The first objective is to find out what competitor website she visited. What is a good starting point? When it comes to

**Expected:** search for all time index="botsv2" sourcetype="pan:traffic" amber then open more client_ip {target_ip} index="botsv2" {target_ip} sourcetype="stream:HTTP" NOT(site=*.microsoft.com OR site=*.windowsupdate.com OR site=*.bing.com OR site=*.digicert.com OR site=*.akamaized.net OR site=*msn.com OR site=*.adnxs.com OR *office.net OR *symcd.com OR site=*gvt1*) | dedup site | table site em.vindale.com www.vindale.com uranus.frothly.local:8014 www.berkbeer.com (correct) index="botsv2" {target_ip} sourcet

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
