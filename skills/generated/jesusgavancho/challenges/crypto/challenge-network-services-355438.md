---
id: challenge-network-services-355438
name: Network Services
description: What is SMB? SMB - Server Message Block Protocol - is a client-server communication protocol used for sharing access to files, printers, serial ports and other resources on a network. [source] Servers make file systems and other resources (printers, named pipes, APIs) available to clients on the network. Client computers may have their own hard disks, but they also want access to the shared file systems and printers on the servers. The SMB protocol is known as a response-request protocol, meaning that it transmits multiple messages between the client and server to establish a connection. Clien
category: crypto
triggers: [network services, general, unknown, network, services]
tools: [nmap, netcat, file, tcpdump, john, hydra, smbclient]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-c1258b4f908f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Network Services

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-c1258b4f908f.json` (`TECH-6A3AD385EBAA8C9C`)
**Source validation:** `imported`

## When to use

- Network Services
- general
- Unknown

## Steps

### 1. Enumerating SMB

Lets Get Started Before we begin, make sure to deploy the room and give it some time to boot. Please be aware, this can take up to five minutes so be patient! Enumeration Enumeration is the process of gathering information on a target in order to find potential attack vectors and aid in exploitation. This process is essential for an attack to be successful, as wasting time with exploits that either don't work or can crash the system can be a waste of energy. Enumeration can be used to gather use Documented artifact: rustscan -a {target_ip} --ulimit 5000 -b 65535 -- -A

### 2. Enumerating SMB (command 2)

Lets Get Started Before we begin, make sure to deploy the room and give it some time to boot. Please be aware, this can take up to five minutes so be patient! Enumeration Enumeration is the process of gathering information on a target in order to find potential attack vectors and aid in exploitation. This process is essential for an attack to be successful, as wasting time with exploits that either don't work or can crash the system can be a waste of energy. Enumeration can be used to gather use Documented artifact: enum4linux -g {target_ip}

### 3. Exploiting SMB

Types of SMB Exploit While there are vulnerabilities such as CVE-2017-7494 that can allow remote code execution by exploiting SMB, you're more likely to encounter a situation where the best way into a system is due to misconfigurations in the system. In this case, we're going to be exploiting anonymous SMB share access- a common misconfiguration that can allow us to gain information that will lead to a shell. Method Breakdown So, from our enumeration stage, we know: The SMB share location The na Documented artifact: Does the share allow anonymous access? Y/N? *Y* *use help to see the commands for smb then use more "Working from home lala.txt"* Great! Have a look around for any interesting documents that could contain valuable information. Who can we assume this profile folder belongs to? *John Cactus* What service has been configured to allow him to work from home? *ssh* Okay! Now we know this, what directory on the share should we look in? *.ssh* This directory contains authentication

**Expected:** What is the name of the file in the anonymous FTP directory? *PUBLIC_NOTICE.txt* What do we think a possible username could be? *Mike* Great! Now we've got details about the FTP server and, crucially, a possible username. Let's see what we can do with that... *No answer needed* ### Exploiting FTP Types of FTP Exploit Similarly to Telnet, when using FTP both the command and data channels are unencrypted. Any data sent over these channels can be intercepted and read. With data from FTP being sent 

### 4. Exploiting SMB (command 2)

Types of SMB Exploit While there are vulnerabilities such as CVE-2017-7494 that can allow remote code execution by exploiting SMB, you're more likely to encounter a situation where the best way into a system is due to misconfigurations in the system. In this case, we're going to be exploiting anonymous SMB share access- a common misconfiguration that can allow us to gain information that will lead to a shell. Method Breakdown So, from our enumeration stage, we know: The SMB share location The na

**Expected:** What is the name of the file in the anonymous FTP directory? *PUBLIC_NOTICE.txt* What do we think a possible username could be? *Mike* Great! Now we've got details about the FTP server and, crucially, a possible username. Let's see what we can do with that... *No answer needed* ### Exploiting FTP Types of FTP Exploit Similarly to Telnet, when using FTP both the command and data channels are unencrypted. Any data sent over these channels can be intercepted and read. With data from FTP being sent 

### 5. Exploiting SMB (command 3)

Types of SMB Exploit While there are vulnerabilities such as CVE-2017-7494 that can allow remote code execution by exploiting SMB, you're more likely to encounter a situation where the best way into a system is due to misconfigurations in the system. In this case, we're going to be exploiting anonymous SMB share access- a common misconfiguration that can allow us to gain information that will lead to a shell. Method Breakdown So, from our enumeration stage, we know: The SMB share location The na

**Expected:** What is the name of the file in the anonymous FTP directory? *PUBLIC_NOTICE.txt* What do we think a possible username could be? *Mike* Great! Now we've got details about the FTP server and, crucially, a possible username. Let's see what we can do with that... *No answer needed* ### Exploiting FTP Types of FTP Exploit Similarly to Telnet, when using FTP both the command and data channels are unencrypted. Any data sent over these channels can be intercepted and read. With data from FTP being sent 

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
