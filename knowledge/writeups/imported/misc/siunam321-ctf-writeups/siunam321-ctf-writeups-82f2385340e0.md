# Warzone 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DFF0DF2A1D4A1A35`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/Warzone2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Warzone2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Welcome to my another writeup! In this TryHackMe Warzone 2 room, you'll learn: Inspecting network traffics via Brim and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this TryHackMe Warzone 2 room, you'll learn: Inspecting network traffics via Brim and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Warzone 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Question 1 - What was the alert signature for A Network Trojan was Detected?
- Question 3 - What was the IP to trigger either alert? Enter your answer in a defanged format.
- Question 4 - Provide the full URI for the malicious downloaded file. In your answer, defang the URI.
- Question 6 - What is the user-agent associated with this network traffic?

## Tools

file, wireshark

## Phases

### analysis: Question 1 - What was the alert signature for A Network Trojan was Detected?

In here, we can use Brim to inspect the PCAP file: Now, we can query a filter to extract the alert signature: Answer: ET MALWARE Likely Evil EXE download from MSXMLHTTP non-exe extension M2

Documented artifact:
event_type=="alert" | count() by alert.category,alert.signature

### analysis: Question 3 - What was the IP to trigger either alert? Enter your answer in a defanged format.

In here, we can just filter the event_type to alert: Answer: 185[.]118[.]164[.]8

Documented artifact:
event_type=="alert"

### analysis: Question 4 - Provide the full URI for the malicious downloaded file. In your answer, defang the URI.

Armed with the attacker IP address, we can use that as the filter query: _path="http" means we only need HTTP requests. Answer: awh93dhkylps5ulnq-be[.]com/czwih/fxla[.]php?l=gap1[.]cab

Documented artifact:
_path=="http" | id.resp_h=={target_ip}

### analysis: Question 6 - What is the user-agent associated with this network traffic?

Again, we can use the HTTP request filter query, and only find the user_agent column: Answer: Mozilla/4.0 (compatible; MSIE 7.0; Windows NT 10.0; WOW64; Trident/8.0; .NET4.0C; .NET4.0E)

Documented artifact:
_path=="http" | id.resp_h=={target_ip} | cut user_agent

### analysis: Question 7 - What other domains do you see in the network traffic that are labelled as malicious by VirusTotal? Enter the domains defanged and in alphabetical order. (format: domain[.]zzz,domain[.]zzz)

While I was finding alert signatures in question 1 and 2, I found a category called Misc activity: Let's find anythings that's related to Misc activity! Hmm... Let's filter HTTP requests that's matched with that source IP address! Hmm... Those 2 domains looks sussy. Answer: a-zcorner[.]com,knockoutlights[.]com

Documented artifact:
_path=="http" id.resp_h=={target_ip} | cut host,uri

### flag_recovery: Question 9 - For the first IP address flagged as Not Suspicious Traffic. According to VirusTotal, there are several domains associated with this one IP address that was flagged as malicious. What were the domains you spotted in the network traffic associated with this IP address? Enter your answer i

Now, we can use the first IP address as the filter: Found 3 unique DNS queries. Answer: ulcertification[.]xyz,tocsicambar[.]xyz,safebanktest[.]top

Documented artifact:
_path=="dns" {target_ip} | cut query | uniq

### analysis: Question 10 - Now for the second IP marked as Not Suspicious Traffic. What was the domain you spotted in the network traffic associated with this IP address? Enter your answer in a defanged format. (format: domain[.]zzz)

Same as the previous question, we can use the second IP address as the filter: Answer: 2partscow[.]top

Documented artifact:
_path=="dns" {target_ip} | cut query

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/Warzone2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Warzone2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
