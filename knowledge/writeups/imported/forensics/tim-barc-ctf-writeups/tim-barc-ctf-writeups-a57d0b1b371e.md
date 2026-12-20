# cyber defenders malware traffic analysis 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3A7A66DB5166167`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_malware_traffic_analysis_2.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_malware_traffic_analysis_2.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Malware Traffic Analysis 2 Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, Zui, NetworkMiner, VirusTotal Summary: This lab involved investigating a Windows VM that was infected with the Sweet Orange exploit kit. I found it relatively difficult, mainly since it’s done over a VM, meaning you are limited on tools along with not being able to analyse extracted files in sandbox environments. Nonetheless, it was enjoyable and is a great lab for practicing your network forensic skills. Scenario: The attached PCAP belongs to an Exploitation Kit infection. As a security blue team member, analyze it using your favorite tool and answer the challenge questions. What is the IP address of the Windows VM that gets infected?

## Concept

Malware Traffic Analysis 2 Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, Zui, NetworkMiner, VirusTotal Summary: This lab involved investigating a Windows VM that was infected with the Sweet Orange exploit kit. I found it relatively difficult, mainly since it’s done over a VM, meaning you are limited on tools along with not being able to analyse extracted files in sandbox environments. Nonetheless, it was enjoyable and is a great lab for practicing your network forensic skills. Scenario: The attached PCAP belongs to an Exploitation Kit infection. As a security blue team member, analyze it using your favorite tool and answer the challenge questions. What is the IP address of the Windows VM that gets infected?

## Objective

Reproduce the documented solution for cyber defenders malware traffic analysis 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:
- TDLR:
- 51439 that responded with a PE file:

## Tools

file, wireshark

## Phases

### analysis: TLDR:

Query for notice alerts in Zui and focus on the one concerning “Malware Detected”. Alternatively, look for GET requests made by the VM to suspicious IPs (IPs that geolocate to countries like Russia). If you load the PCAP into Zui, we can use the following query to look for anything interesting: • Here we can find a record for an executable downloaded from an IP that geolocates to Moscow Russia: Using the following display filter in Wireshark: • We can see the HTTP requests and responses between

**Expected:** _path=="notice"
...
ip.addr=={target_ip} && ip.addr=={target_ip} && http

### analysis: TDLR:

Filter for the IP discovered earlier that we attribute to delivering the exploit kit. You can do so within Zui, Wireshark, or NetworkMiner. Focus on the host field, that shows the FQDN that delivered the exploit kit. My preferred method of determining this is through Zui. We know that {target_ip} is attributed with being the source of the exploit kit, so we can filter for all responses from this host and display some key fields: • Here we can see two unique FQDN’s associated with the malicious

**Expected:** _path=="http" | id.resp_h=={target_ip} | cut host, uri, referrer
...
ip.addr=={target_ip} && http
...
http.host=="hijinksensue.com"
...
frame contains "hijinksensue.com"

### analysis: 51439 that responded with a PE file:

In Wireshark, if you navigate to File > Export Objects > HTTP and filter for trinket, we can export this executable: You can then run the md5sum command against this file: This approach is unnecessary, as we found the hash within the notice log of Zui previously, however, I think it’s important to understand how to do it manually. For some unknown reason, NetworkMiner was unable to extract this file. Answer: 1408275c2e2c8fe5e83227ba371ac6b3 What is the CVE of the exploited vulnerability? If you

**Expected:** frame contains "f.txt"

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_malware_traffic_analysis_2.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_malware_traffic_analysis_2.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
