# cyber defenders malware traffic analysis 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F125646BB3DB3412`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_malware_traffic_analysis_3.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_malware_traffic_analysis_3.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Malware Traffic Analysis 3 Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, Zui, NetworkMiner, VirusTotal, GHex, pesec, Python Summary: This lab involved investigating a Windows host compromised by the Angler exploit kit (EK). It involves investigating a PCAP to identify suspicious activity like malicious redirects, obfuscated payload delivery, and more. I found this challenge quite difficult, some questions were basic, especially the first 8, however, the rest of the questions required a solid understanding of malware deobfuscation. Scenario: The attached PCAP belongs to an Exploitation Kit infection. As a security blue team member, analyze it using your favorite tool and answer the challenge questions. What is the IP address of the infected Windows host?

## Concept

Malware Traffic Analysis 3 Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, Zui, NetworkMiner, VirusTotal, GHex, pesec, Python Summary: This lab involved investigating a Windows host compromised by the Angler exploit kit (EK). It involves investigating a PCAP to identify suspicious activity like malicious redirects, obfuscated payload delivery, and more. I found this challenge quite difficult, some questions were basic, especially the first 8, however, the rest of the questions required a solid understanding of malware deobfuscation. Scenario: The attached PCAP belongs to an Exploitation Kit infection. As a security blue team member, analyze it using your favorite tool and answer the challenge questions. What is the IP address of the infected Windows host?

## Objective

Reproduce the documented solution for cyber defenders malware traffic analysis 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:

## Tools

python, file, wireshark

## Phases

### analysis: TLDR:

Refer to the official walkthrough. Using the following display filter: • If you follow the HTTP stream for GET /680VBFhpBNBJOYXebSxgwLrtbh3g6JFUllqksWFSsGshhwsguyNL26MGul2oZ3b8, we can see something suspicious: The MIME type being application/octet-stream indicates that it is a binary file, meaning it could be an executable, an encrypted payload, or an archive. We can also see the string “dR2b4nh” being repeated multiple times within the payload, which could indicate XOR. To extract this file, w

**Expected:** http.host=="qwe.mvdunalterableairreport.net"
...
dd if=output.bin of=mz.bin bs=1 skip=1425
...
pesec mz.bin
...
_path=="files" mime_type=="application/x-shockwave-flash"
...
_path=="http" id.resp_h=={target_ip} | cut ts, host, uri, referrer

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_malware_traffic_analysis_3.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_malware_traffic_analysis_3.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
