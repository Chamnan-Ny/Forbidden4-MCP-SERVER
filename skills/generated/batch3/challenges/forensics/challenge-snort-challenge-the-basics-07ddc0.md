---
id: challenge-snort-challenge-the-basics-07ddc0
name: Snort Challenge - The Basics
description: Description: Put your snort skills into practice and write snort rules to analyse live capture network traffic. Difficulty: Medium Link: https://tryhackme.com/r/room/snortchallenges1
category: forensics
triggers: [snort challenge - the basics, network_forensics, unknown, snort, challenge, basics]
tools: [curl, wget, strings, file, cyberchef]
artifacts: [.pcap, .log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-tryhackme-rooms-442acf6be34e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Snort Challenge - The Basics

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-tryhackme-rooms-442acf6be34e.json` (`TECH-C518978FB40D9600`)
**Source validation:** `imported`

## When to use

- Snort Challenge - The Basics
- network_forensics
- Unknown

## Steps

### 1. Task 2- WRITING IDS RULES (HTTP)

For this task we are provided with two files inside the folder TASK-2 (HTTP) local.rules is the file we need to edit to write our Snort rules and mx-3.pcap is a capture file containing the traffic we need to analyse for this task. Question 1 Navigate to the task folder and use the given pcap file. Write a rule to detect all TCP packets from or to port 80. What is the number of detected packets you got? Note: You must answer this question correctly before answering the rest of the questions. We'r Documented artifact: # ---------------- # LOCAL RULES # ---------------- # This file intentionally does not come with signatures. Put your local # additions here. alert tcp any 80 <> any any (msg:"Port 80 detected"; sid:100001; rev:1;)

**Expected:** ubuntu:~/Desktop/Exercise-Files$ cd TASK-2\ \(HTTP\)/ ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ ls local.rules mx-3.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r mx-3.pcap -c local.rules -l . ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r snort.log.1743326372 -A full -n 63 ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r snort.log.1743326372 -A full -n 64 ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r snort.log.1743

### 2. Task 2- WRITING IDS RULES (HTTP) (command 2)

For this task we are provided with two files inside the folder TASK-2 (HTTP) local.rules is the file we need to edit to write our Snort rules and mx-3.pcap is a capture file containing the traffic we need to analyse for this task. Question 1 Navigate to the task folder and use the given pcap file. Write a rule to detect all TCP packets from or to port 80. What is the number of detected packets you got? Note: You must answer this question correctly before answering the rest of the questions. We'r

```bash
===============================================================================
Action Stats:
     Alerts:          [REDACTED] ( 35.652%)
     Logged:          [REDACTED] ( 35.652%)
     Passed:            0 (  0.000%)
```

**Expected:** ubuntu:~/Desktop/Exercise-Files$ cd TASK-2\ \(HTTP\)/ ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ ls local.rules mx-3.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r mx-3.pcap -c local.rules -l . ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r snort.log.1743326372 -A full -n 63 ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r snort.log.1743326372 -A full -n 64 ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r snort.log.1743

### 3. Task 2- WRITING IDS RULES (HTTP) (command 3)

For this task we are provided with two files inside the folder TASK-2 (HTTP) local.rules is the file we need to edit to write our Snort rules and mx-3.pcap is a capture file containing the traffic we need to analyse for this task. Question 1 Navigate to the task folder and use the given pcap file. Write a rule to detect all TCP packets from or to port 80. What is the number of detected packets you got? Note: You must answer this question correctly before answering the rest of the questions. We'r

```bash
WARNING: No preprocessors configured for policy 0.
05/13-10:17:10.295515 {target_ip}:3371 -> [REDACTED}:80
TCP TTL:128 TOS:0x0 ID:3917 IpLen:20 DgmLen:761 DF
***AP*** Seq: 0x36C21E28  Ack: 0x2E6B5384  Win: 0x2238  TcpLen: 20
=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+
```

**Expected:** ubuntu:~/Desktop/Exercise-Files$ cd TASK-2\ \(HTTP\)/ ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ ls local.rules mx-3.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r mx-3.pcap -c local.rules -l . ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r snort.log.1743326372 -A full -n 63 ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r snort.log.1743326372 -A full -n 64 ... ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ sudo snort -r snort.log.1743

### 4. Task 3- WRITING IDS RULES (FTP)

Now let's move to the folder for TASK 3 and have a look inside: Once again we have a local.rules file to edit and a network capture to analyse. Question 1 Write a single rule to detect "all TCP port 21" traffic in the given pcap. What is the number of detected packets? We can tackle this very similarly to TASK 2. Add the following rule to local.rules: Now simply run Snort on the given capture file with this new rules file: Our answer is found under the *Action Stats* heading of the output: Quest Documented artifact: alert tcp any 21 <> any any (msg: "Port 21 Detected"; sid:100001; rev:1;)

**Expected:** ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ cd ../TASK-3\ \(FTP\)/ ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ ls ftp-png-gif.pcap local.rules ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snort -c local.rules -r ftp-png-gif.pcap -l . ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snort -c local.rules -r ftp-png-gif.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snort -c local.rules -r ftp-png-gif.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snor

### 5. Task 3- WRITING IDS RULES (FTP) (command 2)

Now let's move to the folder for TASK 3 and have a look inside: Once again we have a local.rules file to edit and a network capture to analyse. Question 1 Write a single rule to detect "all TCP port 21" traffic in the given pcap. What is the number of detected packets? We can tackle this very similarly to TASK 2. Add the following rule to local.rules: Now simply run Snort on the given capture file with this new rules file: Our answer is found under the *Action Stats* heading of the output: Quest

```bash
===============================================================================
Action Stats:
     Alerts:          [REDACTED] ( 72.922%)
     Logged:          [REDACTED] ( 72.922%)
     Passed:            0 (  0.000%)
```

**Expected:** ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ cd ../TASK-3\ \(FTP\)/ ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ ls ftp-png-gif.pcap local.rules ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snort -c local.rules -r ftp-png-gif.pcap -l . ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snort -c local.rules -r ftp-png-gif.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snort -c local.rules -r ftp-png-gif.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snor

### 6. Task 3- WRITING IDS RULES (FTP) (command 3)

Now let's move to the folder for TASK 3 and have a look inside: Once again we have a local.rules file to edit and a network capture to analyse. Question 1 Write a single rule to detect "all TCP port 21" traffic in the given pcap. What is the number of detected packets? We can tackle this very similarly to TASK 2. Add the following rule to local.rules: Now simply run Snort on the given capture file with this new rules file: Our answer is found under the *Action Stats* heading of the output: Quest

```bash
ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo strings snort.log.1743327826 | grep FTP
}220 [REDACTED] FTP Service
~220 [REDACTED] FTP Service
220 [REDACTED] FTP Service
220 [REDACTED] FTP Service
```

**Expected:** ubuntu:~/Desktop/Exercise-Files/TASK-2 (HTTP)$ cd ../TASK-3\ \(FTP\)/ ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ ls ftp-png-gif.pcap local.rules ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snort -c local.rules -r ftp-png-gif.pcap -l . ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snort -c local.rules -r ftp-png-gif.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snort -c local.rules -r ftp-png-gif.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ sudo snor

### 7. Task 4- WRITING IDS RULES (PNG)

Now let's move to the folder for TASK 4 and have a look inside: Question 1 Use the given pcap file. Write a rule to detect the PNG file in the given pcap. Investigate the logs and identify the software name embedded in the packet. This is an interesting question. Since we are analysing individual packets and a single file can be broken up into several packets - how do we detect the transmission of a specific file type over the network? The answer lies in File Signatures. Each file type has a spe Documented artifact: # ---------------- # LOCAL RULES # ---------------- # This file intentionally does not come with signatures. Put your local # additions here. alert icmp any any <> any any (msg: "ICMP Packet Found"; sid: 100001; rev:1;) alert tcp any any <> any any (msg: "PNG file detected"; content:"|89 50 4E 47 0D 0A 1A 0A|"; sid:100002; rev:1;)

**Expected:** ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ cd ../TASK-4\ \(PNG\)/ ubuntu:~/Desktop/Exercise-Files/TASK-4 (PNG)$ ls ftp-png-gif.pcap local.rules ... ubuntu:~/Desktop/Exercise-Files/TASK-4 (PNG)$ sudo snort -c local.rules -r ftp-png-gif.pcap -l . ... ubuntu:~/Desktop/Exercise-Files/TASK-4 (PNG)$ sudo strings snort.log.1743330590 IHDR tEXtSoftware [REDACTED] .IDATx nvfw A)_, ` ^, XBy6 `'?/ ]}gb lYy[) 3W}B= OnOh WLCO/ RnR7 0WGJ ... ubuntu:~/Desktop/Exercise-Files/TASK-4 (PNG)$ rm snort.log.174333

### 8. Task 4- WRITING IDS RULES (PNG) (command 2)

Now let's move to the folder for TASK 4 and have a look inside: Question 1 Use the given pcap file. Write a rule to detect the PNG file in the given pcap. Investigate the logs and identify the software name embedded in the packet. This is an interesting question. Since we are analysing individual packets and a single file can be broken up into several packets - how do we detect the transmission of a specific file type over the network? The answer lies in File Signatures. Each file type has a spe Documented artifact: # ---------------- # LOCAL RULES # ---------------- # This file intentionally does not come with signatures. Put your local # additions here. alert icmp any any <> any any (msg: "ICMP Packet Found"; sid: 100001; rev:1;) #alert tcp any any <> any any (msg: "PNG file detected"; content:"|89 50 4E 47 0D 0A 1A 0A|"; sid:100002; rev:1;) alert tcp any any <> any any (msg: "GIF file detected"; content:"|47 49 46 38 37 61|"; sid:100002; rev:1;) alert tcp any any <> any any (msg: "G

**Expected:** ubuntu:~/Desktop/Exercise-Files/TASK-3 (FTP)$ cd ../TASK-4\ \(PNG\)/ ubuntu:~/Desktop/Exercise-Files/TASK-4 (PNG)$ ls ftp-png-gif.pcap local.rules ... ubuntu:~/Desktop/Exercise-Files/TASK-4 (PNG)$ sudo snort -c local.rules -r ftp-png-gif.pcap -l . ... ubuntu:~/Desktop/Exercise-Files/TASK-4 (PNG)$ sudo strings snort.log.1743330590 IHDR tEXtSoftware [REDACTED] .IDATx nvfw A)_, ` ^, XBy6 `'?/ ]}gb lYy[) 3W}B= OnOh WLCO/ RnR7 0WGJ ... ubuntu:~/Desktop/Exercise-Files/TASK-4 (PNG)$ rm snort.log.174333

### 9. Task 5 - WRITING IDS RULES (Torrent Metafile)

Moving on to the folder for TASK 5: Question 1 Write a rule to detect the torrent metafile in the given pcap. What is the number of detected packets? The hint for this question indicates that we should try matching the contents to a .torrent extension that is used with Torrent metafiles. We can use the following rule for this: You know the drill by now... and our answer is here: Question 2 Investigate the log/alarm files. What is the name of the torrent application? We can answer this using stri Documented artifact: alert tcp any any <> any any (msg:"Torrent metafile detected"; content:".torrent";sid:100001;rev:1;)

**Expected:** ubuntu:~/Desktop/Exercise-Files/TASK-4 (PNG)$ cd ../TASK-5\ \(TorrentMetafile\)/ ubuntu:~/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)$ ls local.rules torrent.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)$ sudo snort -c local.rules -r torrent.pcap -l . ... ubuntu:~/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)$ sudo snort -r snort.log.1743331468 -X

### 10. Task 5 - WRITING IDS RULES (Torrent Metafile) (command 2)

Moving on to the folder for TASK 5: Question 1 Write a rule to detect the torrent metafile in the given pcap. What is the number of detected packets? The hint for this question indicates that we should try matching the contents to a .torrent extension that is used with Torrent metafiles. We can use the following rule for this: You know the drill by now... and our answer is here: Question 2 Investigate the log/alarm files. What is the name of the torrent application? We can answer this using stri

```bash
===============================================================================
Action Stats:
     Alerts:            [REDACTED] (  3.571%)
     Logged:            {REDACTED} (  3.571%)
     Passed:            0 (  0.000%)
```

**Expected:** ubuntu:~/Desktop/Exercise-Files/TASK-4 (PNG)$ cd ../TASK-5\ \(TorrentMetafile\)/ ubuntu:~/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)$ ls local.rules torrent.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)$ sudo snort -c local.rules -r torrent.pcap -l . ... ubuntu:~/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)$ sudo snort -r snort.log.1743331468 -X

### 11. Task 5 - WRITING IDS RULES (Torrent Metafile) (command 3)

Moving on to the folder for TASK 5: Question 1 Write a rule to detect the torrent metafile in the given pcap. What is the number of detected packets? The hint for this question indicates that we should try matching the contents to a .torrent extension that is used with Torrent metafiles. We can use the following rule for this: You know the drill by now... and our answer is here: Question 2 Investigate the log/alarm files. What is the name of the torrent application? We can answer this using stri

```bash
ubuntu:~/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)$ sudo strings snort.log.1743331468
GET /announce?info_hash=%01d%FE%7E%F1%10%5CWvAp%ED%F6%03%C49%D6B%14%F1&peer_id=%B8js%7F%E8%0C%AFh%02Y%967%24e%27V%EEM%16%5B&port=41730&uploaded=0&downloaded=0&left=3767869&compact=1&ip=127.0.0.1&event=started HTTP/1.1
Accept: application/x-[REDACTED]
Accept-Encoding: gzip
User-Agent: RAZA {target_ip}
Host: [REDACTED]:2710
Connection: Keep-Alive
```

**Expected:** ubuntu:~/Desktop/Exercise-Files/TASK-4 (PNG)$ cd ../TASK-5\ \(TorrentMetafile\)/ ubuntu:~/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)$ ls local.rules torrent.pcap ... ubuntu:~/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)$ sudo snort -c local.rules -r torrent.pcap -l . ... ubuntu:~/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)$ sudo snort -r snort.log.1743331468 -X

### 12. Task 6 - TROUBLESHOOTING RULE SYNTAX ERRORS

This time when we navigate to the task folder we see that we have seven different rule files and a single pcap: The task description tells us that; In this section, you need to fix the syntax errors in the given rule files. You can test each ruleset with the following command structure; sudo snort -c local-X.rules -r mx-1.pcap -A console Question 1 Fix the syntax error in local-1.rules file and make it work smoothly. What is the number of the detected packets? Let's start by running the command

```bash
ubuntu:~/Desktop/Exercise-Files/TASK-6 (Troubleshooting)$ sudo snort -c local-1.rules -r mx-1.pcap -A console
Running in IDS mode

        --== Initializing Snort ==--
Initializing Output Plugins!
Initializing Preprocessors!
Initializing Plug-ins!
Parsing Rules file "local-1.rules"
Tagged Packet Limit: 256
Log directory = /var/log/snort

+++++++++++++++++++++++++++++++++++++++++++++++++++
Initializing rule chains...
ERROR: local-1.rules(8) ***Rule--PortVar Parse error: (pos=1,error=not a number)
>>any(msg:
>>^
```

**Expected:** ubuntu:~/Desktop/Exercise-Files/TASK-6 (Troubleshooting)$ ls local-1.rules local-2.rules local-3.rules local-4.rules local-5.rules local-6.rules local-7.rules mx-1.pcap

## Placeholders to review

`REDACTED`, `WARNING`, `TTL`, `TOS`, `TASK`, `FTP`, `GET`, `C49`, `D6B`, `EEM`, `RAZA`, `IDS`, `ERROR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
