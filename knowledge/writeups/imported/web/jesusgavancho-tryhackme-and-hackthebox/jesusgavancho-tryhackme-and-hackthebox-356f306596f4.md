# Splunk 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8BCE802A8D42F252`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Splunk 2.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Splunk%202.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

BOTSv2 Dataset: The data included in this app was generated in August of 2017 by members of Splunk's Security Specialist team - Dave Herrald, Ryan Kovar, Steve Brant, Jim Apger, John Stoner, Ken Westin, David Veuve and James Brodsky. They stood up a few lab environments connected to the Internet. Within the environment they had a few Windows endpoints instrumented with the Splunk Universal Forwarder and Splunk Stream. The forwarders were configured with best practices for Windows endpoint monitoring, including a full Microsoft Sysmon deployment and best practices for Windows Event logging. The environment included a Palo Alto Networks next-generation firewall to capture traffic and provide w

## Concept

BOTSv2 Dataset: The data included in this app was generated in August of 2017 by members of Splunk's Security Specialist team - Dave Herrald, Ryan Kovar, Steve Brant, Jim Apger, John Stoner, Ken Westin, David Veuve and James Brodsky. They stood up a few lab environments connected to the Internet. Within the environment they had a few Windows endpoints instrumented with the Splunk Universal Forwarder and Splunk Stream. The forwarders were configured with best practices for Windows endpoint monitoring, including a full Microsoft Sysmon deployment and best practices for Windows Event logging. The environment included a Palo Alto Networks next-generation firewall to capture traffic and provide w

## Objective

Reproduce the documented solution for Splunk 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Dive into the data
- 100 series questions

## Tools

file, john, cyberchef

## Phases

### analysis: Dive into the data

In this exercise, you assume the persona of Alice Bluebird, the analyst who successfully assisted Wayne Enterprises and was recommended to Grace Hoppy at Frothly (a beer company) to assist them with their recent issues. What Kinds of Events Do We Have? The SPL (Splunk Search Processing Language) command metadata can be used to search for the same kind of information that is found in the Data Summary, with the bonus of being able to search within a specific index, if desired. All time-values are

Documented artifact:
| metadata type=sourcetypes index=botsv2 | eval firstTime=strftime(firstTime,"%Y-%m-%d %H:%M:%S") | eval lastTime=strftime(lastTime,"%Y-%m-%d %H:%M:%S") | eval recentTime=strftime(recentTime,"%Y-%m-%d %H:%M:%S") | sort - totalCount

**Expected:** returned in EPOCH time, so to make the output user readable, the eval command should be used to provide more human-friendly formatting.

### analysis: 100 series questions

The questions below are from the BOTSv2 dataset, questions 100-104. Some additional questions were added. In this task, we'll attempt to help guide you to each question's answer. Note: The approach outlined in this task is not the only approach to tackle each question. Reading the questions below, the focus is on Amber Turing and her communication with a competitor. Question 1 The first objective is to find out what competitor website she visited. What is a good starting point? When it comes to

**Expected:** search for all time 
index="botsv2" sourcetype="pan:traffic" amber
then open more client_ip
	{target_ip}

index="botsv2" {target_ip} sourcetype="stream:HTTP" NOT(site=*.microsoft.com OR site=*.windowsupdate.com OR site=*.bing.com OR site=*.digicert.com OR site=*.akamaized.net OR site=*msn.com OR site=*.adnxs.com OR *office.net OR *symcd.com OR site=*gvt1*)
| dedup site 
| table site

em.vindale.com
www.vindale.com
uranus.frothly.local:8014
www.berkbeer.com (correct)

index="botsv2" {target_ip} sourcetype="stream:HTTP" www.berkbeer.com *ceo*
 
 uri_path: /images/ceoberk.png 

index="botsv2" sourcetype="stream:smtp" amber

 sender: Amber Turing 
   sender_alias: Amber Turing
   sender_email: aturing@froth.ly 

index="botsv2" sourcetype="stream:smtp" aturing@froth.ly berkbeer*
 sender_email: mberk@berkbeer.com 

index="botsv2" sourcetype="stream:smtp" aturing@froth.ly berk*
Give me a call this afternoon if you=
 are free.=C2=A0=0A=0AMartin Berk=0ACEO=0A777.222.8765=0Amberk@

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Splunk 2.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Splunk%202.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
