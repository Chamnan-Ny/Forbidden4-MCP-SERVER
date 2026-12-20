# Brim

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68BB43118ED3EC5D`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Brim.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Brim.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

BRIM is an open-source desktop application that processes pcap files and logs files. Its primary focus is providing search and analytics. In this room, you will learn how to use Brim, process pcap files and investigate log files to find the needle in the haystack! This room expects you to be familiar with basic security concepts and processing Zeek log files. We suggest completing the "Network Fundamentals" path and the "Zeek room" before starting working in this room. https://www.brimdata.io/ A VM is attached to this room. You don't need SSH or RDP; the room provides a "Split View" feature. Exercise files are located in the folder on the desktop. NOTE: DO NOT directly interact with any doma

## Concept

BRIM is an open-source desktop application that processes pcap files and logs files. Its primary focus is providing search and analytics. In this room, you will learn how to use Brim, process pcap files and investigate log files to find the needle in the haystack! This room expects you to be familiar with basic security concepts and processing Zeek log files. We suggest completing the "Network Fundamentals" path and the "Zeek room" before starting working in this room. https://www.brimdata.io/ A VM is attached to this room. You don't need SSH or RDP; the room provides a "Split View" feature. Exercise files are located in the folder on the desktop. NOTE: DO NOT directly interact with any doma

## Objective

Reproduce the documented solution for Brim and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Use Cases
- Exercise: Threat Hunting with Brim | Malware C2 Detection
- Exercise: Threat Hunting with Brim | Crypto Mining
- Exercise: Threat Hunting with Brim | Crypto Mining (command 2)

## Tools

file, wireshark, tshark, tcpdump, whois, dig

## Phases

### analysis: Use Cases

Custom Queries and Use Cases There are a variety of use case examples in traffic analysis. For a security analyst, it is vital to know the common patterns and indicators of anomaly or malicious traffic. In this task, we will cover some of them. Let's review the basics of the Brim queries before focusing on the custom and advanced ones. Brim Query Reference

Documented artifact:
Purpose	Syntax	Example Query
Basic search 	You can search any string and numeric value. 	

Find logs containing an IP address or any value.
{target_ip}

Logical operators 	Or, And, Not. 	

Find logs contain three digits of an IP AND NTP keyword.
192 and NTP

Filter values	"field name" == "value"	

Filter source IP.
id.orig_h=={target_ip}

List specific log file contents
	_path=="log name"
	

List the contents of the conn log file.
_path=="conn"

Count field values 	count () by "field"	

Count the number of the available log files.
count () by _path

Sort findings	sort	

Count the number of the available log files and sort recursively.
count () by _path | sort -r

Cut specific field from a log file	_path=="conn" | cut "field name"	

Cut the source IP, destination port and destination IP addresses from the conn log file.
_path=="conn" | cut id.orig_h, id.resp_p, id.resp_h

List unique values	uniq	

Show the unique network connections. 

_path=="conn" | cut id.orig_h, id.resp_p, id.resp_h | sort | uniq

Note: It is highly suggested to use field names and filtering options and not rely on the blind/irregul

### analysis: Exercise: Threat Hunting with Brim | Malware C2 Detection

Threat Hunting with Brim | Malware C2 Detection It is just another malware campaign spread with CobaltStrike. We know an employee clicks on a link, downloads a file, and then network speed issues and anomalous traffic activity arises. Now, open Brim, import the sample pcap and go through the walkthrough. Let's investigate the traffic sample to detect malicious C2 activities! Let's look at the available logfiles first to see what kind of data artefact we could have. The image on the left shows th

Documented artifact:
ips: {target_ip} , {target_ip}

dns count 184 , let's investigate

hashingold.top -- lasticjugs.top (virustotal)

https://www.virustotal.com/gui/domain/hashingold.top/relations

IP

{target_ip}

{target_ip}

{target_ip}

{target_ip}

{target_ip}

{target_ip} 

https://www.virustotal.com/gui/domain/lasticjugs.top/relations

IP

{target_ip}

{target_ip}

{target_ip}

{target_ip} 

possible ips

_path=="http" | cut id.orig_h, id.resp_h, id.resp_p, method, host, uri | uniq -c | sort value.uri

found the file download from the host: {target_ip} /download/4564.exe

---

_path=="conn" | id.resp_h=={target_ip} | count() by id.resp_p

id.resp_h 443 ---> 328

**Expected:** shows that we have many alternative log files we could rely on.

### analysis: Exercise: Threat Hunting with Brim | Crypto Mining

Threat Hunting with Brim | Crypto Mining Cryptocurrencies are frequently on the agenda with their constantly rising value and legal aspect. The ability to obtain cryptocurrencies by mining other than purchasing is becoming one of the biggest problems in today's corporate environments. Attackers not only compromise the systems and ask for a ransom, but sometimes they also install mining tools (cryptojacking). Other than the attackers and threat actors, sometimes internal threats and misuse of tru

Documented artifact:
id.resp_p==19999 | count() by id.resp_p

### analysis: Exercise: Threat Hunting with Brim | Crypto Mining (command 2)

Threat Hunting with Brim | Crypto Mining Cryptocurrencies are frequently on the agenda with their constantly rising value and legal aspect. The ability to obtain cryptocurrencies by mining other than purchasing is becoming one of the biggest problems in today's corporate environments. Attackers not only compromise the systems and ask for a ransom, but sometimes they also install mining tools (cryptojacking). Other than the attackers and threat actors, sometimes internal threats and misuse of tru

Documented artifact:
id.resp_p==6666 | cut id.resp_p, service | sort | uniq -c

### analysis: Exercise: Threat Hunting with Brim | Crypto Mining (command 3)

Threat Hunting with Brim | Crypto Mining Cryptocurrencies are frequently on the agenda with their constantly rising value and legal aspect. The ability to obtain cryptocurrencies by mining other than purchasing is becoming one of the biggest problems in today's corporate environments. Attackers not only compromise the systems and ask for a ransom, but sometimes they also install mining tools (cryptojacking). Other than the attackers and threat actors, sometimes internal threats and misuse of tru

Documented artifact:
_path=="conn" id.resp_p==8888 id.resp_h=={target_ip} | put total_bytes := orig_bytes + resp_bytes | sort -r total_bytes | cut uid, id, orig_bytes, resp_bytes, total_bytes

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Brim.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Brim.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
