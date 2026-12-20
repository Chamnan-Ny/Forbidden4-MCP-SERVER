# The Watchman's Residue

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1CBED5AEB45B031A`
> Repository: CleanCoderK/Holmes_CTF_2025_HTB
> Original path: 03_The_Watchmans_Residue.md
> Source: https://github.com/CleanCoderK/Holmes_CTF_2025_HTB/blob/f8d8b623a8196e71e60ec1bce02cc42c59877a94/03_The_Watchmans_Residue.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Holmes CTF 2025 HTB
**Difficulty:** 

## Description

Q01) What was the IP address of the decommissioned machine used by the attacker to start a chat session with MSP-HELPDESK-AI? (IPv4 address) First, open the provided pcap file and check for HTTP POST requests by applying the display filter http.request.method == "POST" in Wireshark to view the chat sessions. We observed two IP addresses: {target_ip} and {target_ip}. Upon checking the frame numbers, the first IP ({target_ip}) started a chat session at frame 389, while the second IP ({target_ip}) started at frame 1465. Based on frame 3154, we observed that {target_ip} is suspicious, and it was the IP address of the decommissioned machine.

## Concept

Q01) What was the IP address of the decommissioned machine used by the attacker to start a chat session with MSP-HELPDESK-AI? (IPv4 address) First, open the provided pcap file and check for HTTP POST requests by applying the display filter http.request.method == "POST" in Wireshark to view the chat sessions. We observed two IP addresses: {target_ip} and {target_ip}. Upon checking the frame numbers, the first IP ({target_ip}) started a chat session at frame 389, while the second IP ({target_ip}) started at frame 1465. Based on frame 3154, we observed that {target_ip} is suspicious, and it was the IP address of the decommissioned machine.

## Objective

Reproduce the documented solution for The Watchman's Residue and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Q07, Q08, Q18
- Q09
- Q10
- Q15

## Tools

file, wireshark, john

## Phases

### analysis: Q07, Q08, Q18

Q07) When did the attacker remotely access Cogwork Central Workstation? (YYYY-MM-DD HH:MM:SS) Q08) What was the RMM Account name used by the attacker? (string) Q18) When did the malicious RMM session end? (YYYY-MM-DD HH:MM:SS) We observed TeamViewer installed in the provided triage files at TRIAGE_IMAGE_COGWORK-CENTRAL\C\Program Files\TeamViewer. Upon reviewing the Connections_incoming.txt file, we identified three connections. The last connection was established using the username "James Moriar

```bash
545021772	Cog-IT-ADMIN3	13-08-2025 10:12:35	13-08-2025 10:25:05	Cogwork_Admin	RemoteControl	{584b3e18-f0af-49e9-af50-f4de1b82e8df}
545021772	Cog-IT-ADMIN3	15-08-2025 06:53:09	15-08-2025 06:55:10	Cogwork_Admin	RemoteControl	{0fa00d03-3c00-46ed-8306-be9b6f2977fa}
514162531	James Moriarty	20-08-2025 09:58:25	20-08-2025 10:14:27	Cogwork_Admin	RemoteControl	{7ca6431e-30f6-45e3-9ac6-0ef1e0cecb6a}
```

### analysis: Q09

Q09) What was the machine's internal IP address from which the attacker connected? (IPv4 address) In the TeamViewer logs, the entry "punch received" refers to a successful network punch-through event, indicating that a connection attempt was able to traverse firewalls or NAT and establish a communication channel. A search for the phrase "punch received" was conducted in the TeamViewer15_Logfile.txt file located at TRIAGE_IMAGE_COGWORK-CENTRAL\C\Program Files\TeamViewer.

```bash
2025/08/20 10:58:36.813  2804       3076 S0   UDPv4: punch received a={target_ip}:55408: (*)
```

### analysis: Q10

Q10) The attacker brought some tools to the compromised workstation to achieve its objectives. Under which path were these tools staged? We observed some interesting files and directories in "TRIAGE_IMAGE_COGWORK-CENTRAL\C\Users\Cogwork_Admin\AppData\Roaming\Microsoft\Windows\Recent". To further investigate, we used Eric Zimmerman's MFTECmd.exe tool to parse the USN journal data and check for logged changes to those files. When we hover over the pointer to the safe shortcut folder, it shows "C:\

```bash
MFTECmd.exe -f '.\The_Watchman''s_Residue\TRIAGE_IMAGE_COGWORK-CENTRAL\C\$Extend\$J' --csv . --csvf journal_log.csv
```

**Expected:** shows "C:\Windows\Temp".

### analysis: Q15

Q15) When did the attacker access and read a txt file, which was probably the output of one of the tools they brought, due to the naming convention of the file? (YYYY-MM-DD HH:MM:SS)

```bash
LECmd.exe -f '.\The_Watchman''s_Residue\TRIAGE_IMAGE_COGWORK-CENTRAL\C\Users\Cogwork_Admin\AppData\Roaming\Microsoft\Windows\Recent' --csv . --csvf links_logs.csv
```

### analysis: Q19

Q19) The attacker found a password from exfiltrated files, allowing him to move laterally further into CogWork-1 infrastructure. What are the credentials for Heisen-9-WS-6? (user:password) We used keepass2john to extract the hash and cracked it with John. Then we opened the database file and obtained the username and password for Heisen-9-WS-6.

```bash
➜  keepass2john 'acquired file (critical).kdbx'
acquired file (critical):$keepass$*2*60000*0*7b4f7711f96d9f062110d48b1c457de6b89e291b826986458642fa4c60ea7bf6*befbbe1e7a2ed2d66cfdb43c63f755223a5047432367446853643edb83dbeca8*97d7a47bd2b7b30eba5b7b4adef27f80*93788171c3dd00341f77d3a7472f128c4b1fded44d043f1567eac64ac7de1cdc*e9158bafaf5877f338e49a6a1adc6f7be8a647e76d01173ea2df162070fb8957

➜  cat hash.txt
acquired file (critical):$keepass$*2*60000*0*7b4f7711f96d9f062110d48b1c457de6b89e291b826986458642fa4c60ea7bf6*befbbe1e7a2ed2d66cfdb43c63f755223a5047432367446853643edb83dbeca8*97d7a47bd2b7b30eba5b7b4adef27f80*93788171c3dd00341f77d3a7472f128c4b1fded44d043f1567eac64ac7de1cdc*e9158bafaf5877f338e49a6a1adc6f7be8a647e76d01173ea2df162070fb8957

➜  john --wordlist=/usr/share/wordlists/rockyou.txt hash.txt
Using default input encoding: UTF-8
Loaded 1 password hash (KeePass [SHA256 AES 32/64])
Cost 1 (iteration count) is 60000 for all loaded hashes
Cost 2 (version) is 2 for all loaded hashes
Cost 3 (algorithm [0=AES 1=TwoFish 2=ChaCha]) is 0 for all loaded hashes
Will run 4 OpenMP threads
Press 'q' or Ctrl-C to abort, almost any other key for status
cutiepie14       (acquired file (critical))
1g 0:00:03:52 DONE (2025-09-26 03:13) 0.004310g/s 185.7p/s 185.7c/s 185.7C/s devilboy..cutiepie!
Use the "--show" option to display all of the cracked passwords reliably
Session completed.

➜  john --show hash.txt
acquired file (critical):cutiepie14

1 password hash cracked, 0 left
```

## Source

- Repository: `CleanCoderK/Holmes_CTF_2025_HTB`
- Path: `03_The_Watchmans_Residue.md`
- Commit: `f8d8b623a8196e71e60ec1bce02cc42c59877a94`
- URL: https://github.com/CleanCoderK/Holmes_CTF_2025_HTB/blob/f8d8b623a8196e71e60ec1bce02cc42c59877a94/03_The_Watchmans_Residue.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
