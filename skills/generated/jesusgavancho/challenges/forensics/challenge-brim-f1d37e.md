---
id: challenge-brim-f1d37e
name: Brim
description: BRIM is an open-source desktop application that processes pcap files and logs files. Its primary focus is providing search and analytics. In this room, you will learn how to use Brim, process pcap files and investigate log files to find the needle in the haystack! This room expects you to be familiar with basic security concepts and processing Zeek log files. We suggest completing the "Network Fundamentals" path and the "Zeek room" before starting working in this room. https://www.brimdata.io/ A VM is attached to this room. You don't need SSH or RDP; the room provides a "Split View" feature. E
category: forensics
triggers: [brim, network_forensics, unknown]
tools: [file, wireshark, tshark, tcpdump, whois, dig]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-aef4b7deec53
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Brim

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-aef4b7deec53.json` (`TECH-68BB43118ED3EC5D`)
**Source validation:** `imported`

## When to use

- Brim
- network_forensics
- Unknown

## Steps

### 1. Use Cases

Custom Queries and Use Cases There are a variety of use case examples in traffic analysis. For a security analyst, it is vital to know the common patterns and indicators of anomaly or malicious traffic. In this task, we will cover some of them. Let's review the basics of the Brim queries before focusing on the custom and advanced ones. Brim Query Reference Documented artifact: Purpose Syntax Example Query Basic search You can search any string and numeric value. Find logs containing an IP address or any value. {target_ip} Logical operators Or, And, Not. Find logs contain three digits of an IP AND NTP keyword. 192 and NTP Filter values "field name" == "value" Filter source IP. id.orig_h=={target_ip} List specific log file contents _path=="log name" List the contents of the conn log file. _path=="conn" Count field values count () by "field" Count the number of the available log files. count () by _path Sort findings sort Count the number of the available log files and sort recursively. c

### 2. Exercise: Threat Hunting with Brim | Malware C2 Detection

Threat Hunting with Brim | Malware C2 Detection It is just another malware campaign spread with CobaltStrike. We know an employee clicks on a link, downloads a file, and then network speed issues and anomalous traffic activity arises. Now, open Brim, import the sample pcap and go through the walkthrough. Let's investigate the traffic sample to detect malicious C2 activities! Let's look at the available logfiles first to see what kind of data artefact we could have. The image on the left shows th Documented artifact: ips: {target_ip} , {target_ip} dns count 184 , let's investigate hashingold.top -- lasticjugs.top (virustotal) https://www.virustotal.com/gui/domain/hashingold.top/relations IP {target_ip} {target_ip} {target_ip} {target_ip} {target_ip} {target_ip} https://www.virustotal.com/gui/domain/lasticjugs.top/relations IP {target_ip} {target_ip} {target_ip} {target_ip} possible ips _path=="http" | cut id.orig_h, id.resp_h, id.resp_p, method, host, uri | uniq -c | sort value.uri foun

**Expected:** shows that we have many alternative log files we could rely on.

### 3. Exercise: Threat Hunting with Brim | Crypto Mining

Threat Hunting with Brim | Crypto Mining Cryptocurrencies are frequently on the agenda with their constantly rising value and legal aspect. The ability to obtain cryptocurrencies by mining other than purchasing is becoming one of the biggest problems in today's corporate environments. Attackers not only compromise the systems and ask for a ransom, but sometimes they also install mining tools (cryptojacking). Other than the attackers and threat actors, sometimes internal threats and misuse of tru Documented artifact: id.resp_p==19999 | count() by id.resp_p

### 4. Exercise: Threat Hunting with Brim | Crypto Mining (command 2)

Threat Hunting with Brim | Crypto Mining Cryptocurrencies are frequently on the agenda with their constantly rising value and legal aspect. The ability to obtain cryptocurrencies by mining other than purchasing is becoming one of the biggest problems in today's corporate environments. Attackers not only compromise the systems and ask for a ransom, but sometimes they also install mining tools (cryptojacking). Other than the attackers and threat actors, sometimes internal threats and misuse of tru Documented artifact: id.resp_p==6666 | cut id.resp_p, service | sort | uniq -c

### 5. Exercise: Threat Hunting with Brim | Crypto Mining (command 3)

Threat Hunting with Brim | Crypto Mining Cryptocurrencies are frequently on the agenda with their constantly rising value and legal aspect. The ability to obtain cryptocurrencies by mining other than purchasing is becoming one of the biggest problems in today's corporate environments. Attackers not only compromise the systems and ask for a ransom, but sometimes they also install mining tools (cryptojacking). Other than the attackers and threat actors, sometimes internal threats and misuse of tru Documented artifact: _path=="conn" id.resp_p==8888 id.resp_h=={target_ip} | put total_bytes := orig_bytes + resp_bytes | sort -r total_bytes | cut uid, id, orig_bytes, resp_bytes, total_bytes

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
