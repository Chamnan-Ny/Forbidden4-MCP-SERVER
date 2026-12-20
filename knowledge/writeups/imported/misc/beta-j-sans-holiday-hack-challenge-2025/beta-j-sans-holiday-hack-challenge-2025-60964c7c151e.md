# TASK 6 - Intro to Nmap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-493FEEDD64403212`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2025
> Original path: ACT 1/ACT1 - TASK06 - Intro to Nmap.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%201/ACT1%20-%20TASK06%20-%20Intro%20to%20Nmap.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2025
**Difficulty:** 

## Description

Meet Eric in the hotel parking lot for Nmap know-how and scanning secrets. Help him connect to the wardriving rig on his motorcycle!

## Concept

Meet Eric in the hotel parking lot for Nmap know-how and scanning secrets. Help him connect to the wardriving rig on his motorcycle!

## Objective

Meet Eric in the hotel parking lot for Nmap know-how and scanning secrets. Help him connect to the wardriving rig on his motorcycle!

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :

## Tools

nmap, netcat, python

## Phases

### analysis: PROCEDURE :

1) When run without any options, nmap performs a TCP port scan of the top 1000 ports. Run a default nmap scan of {target_ip} and see which port is open. 2) Sometimes the top 1000 ports are not enough. Run an nmap scan of all TCP ports on {target_ip} and see which port is open. 3) Nmap can also scan a range of IP addresses. Scan the range {target_ip} - {target_ip} and see which has a port open. 4) Nmap has a version detection engine, to help determine what services are running on a given port. Wh

**Expected:** Welcome to the Intro to Nmap terminal!  We will learn some Nmap basics by running commands to answer the questions asked, which will guide us in finding and connecting to the wardriving rig's service. 
Run the command "hint" to receive a hint.
...
elf@d62f7bc9fed1:~$ nmap {target_ip}
Starting Nmap 7.80 ( https://nmap.org ) at 2025-11-07 15:10 UTC
Nmap scan report for {target_ip}
Host is up (0.000070s latency).
Not shown: 999 closed ports
PORT     STATE SERVICE
8080/tcp open  http-proxy

Nmap done: 1 IP address (1 host up) scanned in 0.38 seconds
...
elf@7edfd42fe376:~$ nmap {target_ip} -p-
Starting Nmap 7.80 ( https://nmap.org ) at 2025-11-07 15:12 UTC
Nmap scan report for {target_ip}
Host is up (0.000050s latency).
Not shown: 65534 closed ports
PORT      STATE SERVICE
24601/tcp open  unknown

Nmap done: 1 IP address (1 host up) scanned in 1.68 seconds
...
elf@6f54b12d97f7:~$ nmap {target_ip}-28 -p-
Starting Nmap 7.80 ( https://nmap.org ) at 2025-11-07 15:13 UTC
Nmap scan report for {target_ip}
Host is up (0.00029s latency).
All 65535 scanned ports on {target_ip} are closed

Nmap scan report for {target_ip}
Host is up (0.000046s latency).
All 65535 scanned ports on {target_ip} are

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2025`
- Path: `ACT 1/ACT1 - TASK06 - Intro to Nmap.md`
- Commit: `ae52c4eae2f1b890bdcd4006494744d391f3b5fe`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%201/ACT1%20-%20TASK06%20-%20Intro%20to%20Nmap.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
