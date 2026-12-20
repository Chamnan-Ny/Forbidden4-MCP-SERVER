---
id: challenge-warzone-2-b9cea3
name: Warzone 2
description: Welcome to my another writeup! In this TryHackMe Warzone 2 room, you'll learn: Inspecting network traffics via Brim and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: misc
triggers: [warzone 2, networking, tryhackme, warzone]
tools: [file, wireshark]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-82f2385340e0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Warzone 2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-82f2385340e0.json` (`TECH-DFF0DF2A1D4A1A35`)
**Source validation:** `imported`

## When to use

- Warzone 2
- networking
- TryHackMe

## Steps

### 1. Question 1 - What was the alert signature for A Network Trojan was Detected?

In here, we can use Brim to inspect the PCAP file: Now, we can query a filter to extract the alert signature: Answer: ET MALWARE Likely Evil EXE download from MSXMLHTTP non-exe extension M2 Documented artifact: event_type=="alert" | count() by alert.category,alert.signature

### 2. Question 3 - What was the IP to trigger either alert? Enter your answer in a defanged format.

In here, we can just filter the event_type to alert: Answer: 185[.]118[.]164[.]8 Documented artifact: event_type=="alert"

### 3. Question 4 - Provide the full URI for the malicious downloaded file. In your answer, defang the URI.

Armed with the attacker IP address, we can use that as the filter query: _path="http" means we only need HTTP requests. Answer: awh93dhkylps5ulnq-be[.]com/czwih/fxla[.]php?l=gap1[.]cab Documented artifact: _path=="http" | id.resp_h=={target_ip}

### 4. Question 6 - What is the user-agent associated with this network traffic?

Again, we can use the HTTP request filter query, and only find the user_agent column: Answer: Mozilla/4.0 (compatible; MSIE 7.0; Windows NT 10.0; WOW64; Trident/8.0; .NET4.0C; .NET4.0E) Documented artifact: _path=="http" | id.resp_h=={target_ip} | cut user_agent

### 5. Question 7 - What other domains do you see in the network traffic that are labelled as malicious by VirusTotal? Enter the domains defanged and in alphabetical o

While I was finding alert signatures in question 1 and 2, I found a category called Misc activity: Let's find anythings that's related to Misc activity! Hmm... Let's filter HTTP requests that's matched with that source IP address! Hmm... Those 2 domains looks sussy. Answer: a-zcorner[.]com,knockoutlights[.]com Documented artifact: _path=="http" id.resp_h=={target_ip} | cut host,uri

### 6. Question 9 - For the first IP address flagged as Not Suspicious Traffic. According to VirusTotal, there are several domains associated with this one IP address 

Now, we can use the first IP address as the filter: Found 3 unique DNS queries. Answer: ulcertification[.]xyz,tocsicambar[.]xyz,safebanktest[.]top Documented artifact: _path=="dns" {target_ip} | cut query | uniq

### 7. Question 10 - Now for the second IP marked as Not Suspicious Traffic. What was the domain you spotted in the network traffic associated with this IP address? En

Same as the previous question, we can use the second IP address as the filter: Answer: 2partscow[.]top Documented artifact: _path=="dns" {target_ip} | cut query

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
