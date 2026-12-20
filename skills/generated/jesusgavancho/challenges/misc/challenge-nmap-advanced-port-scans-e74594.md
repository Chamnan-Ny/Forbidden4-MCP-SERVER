---
id: challenge-nmap-advanced-port-scans-e74594
name: Nmap Advanced Port Scans
description: This room is the third in the Nmap series (part of the Introduction to Network Security module). In the first two rooms, we learned about live host discovery and basic port scans. Nmap Live Host Discovery Nmap Basic Port Scans Nmap Advanced Port Scans Nmap Post Port Scans In Nmap Basic Port Scans, we covered TCP flags and reviewed the TCP 3-way handshake. To initiate a connection, TCP requires the first packet to have the SYN flag set. Consequently, we can tell if a TCP port is open based on the response we receive. Security researchers and hackers contemplated the TCP flags, shown in the figu
category: misc
triggers: [nmap advanced port scans, networking, unknown, nmap, advanced, port, scans]
tools: [nmap]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-c43099121be6
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Nmap Advanced Port Scans

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-c43099121be6.json` (`TECH-91DAA16C040CEBFE`)
**Source validation:** `imported`

## When to use

- Nmap Advanced Port Scans
- networking
- Unknown

## Steps

### 1. TCP Null Scan, FIN Scan, and Xmas Scan

Let’s start with the following three types of scans: Null Scan FIN Scan Xmas Scan Null Scan The null scan does not set any flag; all six flag bits are set to zero. You can choose this scan using the -sN option. A TCP packet with no flags set will not trigger any response when it reaches an open port, as shown in the figure below. Therefore, from Nmap’s perspective, a lack of reply in a null scan indicates that either the port is open or a firewall is blocking the packet. However, we expect the t

**Expected:** ┌──(kali㉿kali)-[~] └─$ sudo nmap -sF {target_ip} Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 16:50 EDT Nmap scan report for {target_ip} Host is up (0.20s latency). Not shown: 993 closed tcp ports (reset) PORT STATE SERVICE 22/tcp open|filtered ssh 25/tcp open|filtered smtp 53/tcp open|filtered domain 80/tcp open|filtered http 110/tcp open|filtered pop3 111/tcp open|filtered rpcbind 143/tcp open|filtered imap Nmap done: 1 IP address (1 host up) scanned in 14.80 seconds ... ┌──(kali㉿kali

### 2. TCP ACK, Window, and Custom Scan

This task will cover how to perform a TCP ACK scan, a TCP window scan, and how to create your custom flag scan. TCP ACK Scan Let’s start with the TCP ACK scan. As the name implies, an ACK scan will send a TCP packet with the ACK flag set. Use the -sA option to choose this scan. As we show in the figure below, the target would respond to the ACK with RST regardless of the state of the port. This behaviour happens because a TCP packet with the ACK flag set should be sent only in response to a rece

**Expected:** ┌──(kali㉿kali)-[~] └─$ sudo nmap -sA {target_ip} [sudo] password for kali: Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 17:33 EDT Nmap scan report for {target_ip} Host is up (0.20s latency). Not shown: 981 filtered tcp ports (no-response), 15 filtered tcp ports (host-prohibited) PORT STATE SERVICE 22/tcp unfiltered ssh 25/tcp unfiltered smtp 80/tcp unfiltered http 443/tcp unfiltered https Nmap done: 1 IP address (1 host up) scanned in 10.93 seconds

### 3. Spoofing and Decoys

In some network setups, you will be able to scan a target system using a spoofed IP address and even a spoofed MAC address. Such a scan is only beneficial in a situation where you can guarantee to capture the response. If you try to scan a target from some random network using a spoofed IP address, chances are you won’t have any response routed to you, and the scan results could be unreliable. The following figure shows the attacker launching the command nmap -S SPOOFED_IP {target_ip}. Consequen

**Expected:** ┌──(kali㉿kali)-[~] └─$ sudo nmap -D {target_ip},{target_ip},ME {target_ip} Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 18:28 EDT Nmap scan report for {target_ip} Host is up (0.19s latency). Not shown: 984 filtered tcp ports (no-response), 12 filtered tcp ports (host-prohibited) PORT STATE SERVICE 22/tcp open ssh 25/tcp open smtp 80/tcp open http 443/tcp closed https Nmap done: 1 IP address (1 host up) scanned in 10.41 seconds

### 4. Fragmented Packets

Firewall A firewall is a piece of software or hardware that permits packets to pass through or blocks them. It functions based on firewall rules, summarized as blocking all traffic with exceptions or allowing all traffic with exceptions. For instance, you might block all traffic to your server except those coming to your web server. A traditional firewall inspects, at least, the IP header and the transport layer header. A more sophisticated firewall would also try to examine the data carried by

**Expected:** ┌──(kali㉿kali)-[~] └─$ sudo nmap -sS -p80 -ff {target_ip} [sudo] password for kali: Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 18:48 EDT Nmap scan report for {target_ip} Host is up (0.19s latency). PORT STATE SERVICE 80/tcp filtered http Nmap done: 1 IP address (1 host up) scanned in 2.40 seconds

### 5. Getting More Details

You might consider adding --reason if you want Nmap to provide more details regarding its reasoning and conclusions. Consider the two scans below to the system; however, the latter adds --reason. Pentester Terminal pentester@TryHackMe$ sudo nmap -sS {target_ip} Starting Nmap 7.60 ( https://nmap.org ) at 2021-08-30 10:39 BST Nmap scan report for ip-10-10-252-27.eu-west-1.compute.internal ({target_ip}) Host is up (0.0020s latency). Not shown: 994 closed ports PORT STATE SERVICE 22/tcp open ssh 2

**Expected:** ┌──(kali㉿kali)-[~] └─$ sudo nmap -sS -F --reason {target_ip} Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 19:00 EDT Nmap scan report for {target_ip} Host is up, received echo-reply ttl 63 (0.19s latency). Not shown: 94 closed tcp ports (reset) PORT STATE SERVICE REASON 22/tcp open ssh syn-ack ttl 63 25/tcp open smtp syn-ack ttl 63 80/tcp open http syn-ack ttl 63 110/tcp open pop3 syn-ack ttl 63 111/tcp open rpcbind syn-ack ttl 63 143/tcp open imap syn-ack ttl 63 Nmap done: 1 IP address 

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
