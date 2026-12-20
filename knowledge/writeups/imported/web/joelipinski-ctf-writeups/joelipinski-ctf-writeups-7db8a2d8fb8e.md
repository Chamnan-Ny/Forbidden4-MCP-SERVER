# Winter 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E6AD739BB150971`
> Repository: JoeLipinski/CTF-Writeups
> Original path: markdown/Cyber Quest/Winter 2025.md
> Source: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Cyber%20Quest/Winter%202025.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Before you begin, please download and install Wireshark (1.4.6 or later), and then download the following ZIP file (containing 10 files) for analysis: Cyber Quest: Winter 2025 Resources

## Concept

Before you begin, please download and install Wireshark (1.4.6 or later), and then download the following ZIP file (containing 10 files) for analysis: Cyber Quest: Winter 2025 Resources

## Objective

Reproduce the documented solution for Winter 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Question

## Tools

nmap, file, wireshark

## Phases

### analysis: Question

One of your web servers was attacked with command injection using the string {target_ip}; cat /etc/passwd and then {target_ip} && /etc/passwd. Filtering the ; and & characters will prevent all forms of command injection: true or false? Select one: True

**Expected:** False

### analysis: Question

A technician is troubleshooting the network and sends you an unusual packet to examine. He copied the packet from his terminal and provided you the file packetcopy.txt in your resources folder. Identify which of the following statements is correct. Mark all that apply. Select one or more: There is no IP header present

**Expected:** The packet contains ICMP
...
The sending host is {target_ip}

### analysis: Question

You are reviewing the configuration of a system that has just been built by a technician. You note that by default, Postfix's SMTPD_LISTEN_REMOTE option is set to yes. What is the impact of this? Select one: This option is irrelevant Postfix is listening and may be able to send mail locally to the network

**Expected:** Postfix is listening and is likely reachable from the network

### analysis: Question

What version of SMB did Microsoft introduce with Server 2012? Hint: It introduced share level encryption. Select one: SMBv4 SMBv2

**Expected:** SMBv3

### analysis: Question

Which of the following represents the weakest security setting on a Linux file system? Select one: chmod 755 chmod 444

```bash
chmod 777
```

### analysis: Question

Which of the following in particular are a security concern on a network using VLANs? Mark all that apply. Select one or more: Directed ICMP traffic

**Expected:** Attacks against exposed daemons like DHCP
Double tagging

### analysis: Question

On your web server, you locate a PHP script which has been accessed a great deal frequently. Analyze call.php from the resources folder. From this code, is this script likely good or bad? Select one: It is not a security risk

**Expected:** It is a security risk

### analysis: Question

Review the web log apache2.log from the resources folder. Which of the statements are likely true? Mark all that apply. Select one or more:

**Expected:** The web server is being scanned for vulnerabilities
The traffic is from the Internet
The user agent is likely spoofed

### analysis: Question

An attacker runs an nmap scan on your network with the following syntax: nmap -D {target_ip},{target_ip} {target_ip} Which of the following statements is correct? Select one: The command will use {target_ip}, {target_ip} and {target_ip} as decoys The command will scan {target_ip} and use {target_ip} and {target_ip} as decoys

**Expected:** The command will scan {target_ip} and attempt to use {target_ip} and {target_ip} as decoys

### analysis: Question

Your IPS vendor's security system is updating from the Internet and downloads a configuration file called up2date.config. This file is included in the resources directory. Identify if there is a security problem with this file and if so, enter the password they reveal (if not, leave this question blank).

**Expected:** Answer: awesomesauce1996

### analysis: Question

On a Windows network, which of the following is the least secure mechanism of exchanging credentials? Select one: NTLM NTLM2 Kerberos

**Expected:** LanMan

### analysis: Question

You are reviewing the history on one of the Linux boxes in your environment. A co-worker's administrative account has the following series of actions. What has he done? cd /bin; ln -s /bin/bash rbash; vi /etc/passwd Select one: Created a link to bash for performance and assigned it to users Created a backup of the bash shell and changed a user password Created a backdoor on the system

**Expected:** Created a restricted shell environment

## Source

- Repository: `JoeLipinski/CTF-Writeups`
- Path: `markdown/Cyber Quest/Winter 2025.md`
- Commit: `5252d88d73c4d69499573bae113eeee6ccca2699`
- URL: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Cyber%20Quest/Winter%202025.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
