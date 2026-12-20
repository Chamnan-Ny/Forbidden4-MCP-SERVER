# Cyber Kill Chain

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-909B3B8C378F34BB`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Incident handling with Splunk.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Incident%20handling%20with%20Splunk.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

In this exercise, we will investigate a cyber attack in which the attacker defaced an organization's website. This organization has Splunk as a SIEM solution setup. Our task as a Security Analysis would be to investigate this cyber attack and map the attacker's activities into all 7 of the Cyber Kill Chain Phases. It is important to note that we don't need to follow the sequence of the cyber kill chain during the Investigation. One finding in one phase will lead to another finding that may have mapped into some other phase.

## Concept

In this exercise, we will investigate a cyber attack in which the attacker defaced an organization's website. This organization has Splunk as a SIEM solution setup. Our task as a Security Analysis would be to investigate this cyber attack and map the attacker's activities into all 7 of the Cyber Kill Chain Phases. It is important to note that we don't need to follow the sequence of the cyber kill chain during the Investigation. One finding in one phase will lead to another finding that may have mapped into some other phase.

## Objective

Action on Objective As the website was defaced due to a successful attack by the adversary, it would be helpful to understand better what ended up on the website that caused defacement. As an analyst, our first quest could be to figure out the traffic flow that could lead us to the answer to this question. There can be a different approach to finding the answer to this question. We will start our investigation by examining the Suricata log source and the IP addresses communicating with the webserver {target_ip}. Search Query:index=botsv1 dest={target_ip} sourcetype=suricata The logs do not show any external IP communicating with the server. Let us change the flow direction to see if an

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance Phase
- Exploitation Phase

## Tools

python, strings, file, whois, dig

## Phases

### recon: Reconnaissance Phase

Reconnaissance Phase Reconnaissance is an attempt to discover and collect information about a target. It could be knowledge about the system in use, the web application, employees or location, etc. We will start our analysis by examining any reconnaissance attempt against the webserver imreallynotbatman.com. From an analyst perspective, where do we first need to look? If we look at the available log sources, we will find some log sources covering the network traffic, which means all the inbound

### exploitation: Exploitation Phase

Exploitation Phase The attacker needs to exploit the vulnerability to gain access to the system/server. In this task, we will look at the potential exploitation attempt from the attacker against our web server and see if the attacker got successful in exploiting or not. To begin our investigation, let's note the information we have so far: We found two IP addresses from the reconnaissance phase with sending requests to our server. One of the IPs {target_ip} was seen attempting to scan the serve

**Expected:** show the result.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Incident handling with Splunk.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Incident%20handling%20with%20Splunk.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
