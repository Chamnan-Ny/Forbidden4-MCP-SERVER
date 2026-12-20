# Snort Challenge The Basics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB6C8C94B4951319`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Snort Challenge - The Basics.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Snort%20Challenge%20-%20The%20Basics.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

The room invites you a challenge to investigate a series of traffic data and stop malicious activity under two different scenarios. Let's start working with Snort to analyse live and captured traffic. We recommend completing the Snort room first, which will teach you how to use the tool in depth. Exercise files for each task are located on the desktop as follows;

## Concept

The room invites you a challenge to investigate a series of traffic data and stop malicious activity under two different scenarios. Let's start working with Snort to analyse live and captured traffic. We recommend completing the Snort room first, which will teach you how to use the tool in depth. Exercise files for each task are located on the desktop as follows;

## Objective

Reproduce the documented solution for Snort Challenge The Basics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writing IDS Rules (HTTP)
- Writing IDS Rules (HTTP) (command 2)
- Writing IDS Rules (HTTP) (command 3)
- Writing IDS Rules (FTP)

## Tools

curl, wget, file, cyberchef

## Phases

### analysis: Writing IDS Rules (HTTP)

Let's create IDS Rules for HTTP traffic! Navigate to the task folder. Use the given pcap file. Write rules to detect "all TCP port 80 traffic" packets in the given pcap file. What is the number of detected packets? Note: You must answer this question correctly before answering the rest of the questions in this task. You need to investigate inbound and outbound traffic on port 80. Writing two simple rules will help you. 328* Investigate the log file. What is the destination address of packet 63?

Documented artifact:
┌──(kali㉿kali)-[~]
└─$ mkpasswd -m sha-512 Password1234
$6$337LYJ6n9X7PMx.h$wIKtRS.RoAzgfLcxSy0o7RN6.2degI2bvcfUKtLANJKuzjsx6vsExWBjaB65Dv988VkqL9TD4a69yiTV16jMq/
                                                                                          
┌──(kali㉿kali)-[~]
└─$ ssh ubuntu@{target_ip} 
The authenticity of host '{target_ip} ({target_ip})' can't be established.
ED25519 key fingerprint is SHA256:9VinV6lSzIVHKOLNhG4WlbqlDOlI1KC2yfBl5TJqVsI.
This key is not known by any other names
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '{target_ip}' (ED25519) to the list of known hosts.
ubuntu@{target_ip}'s password: 
<REDACTED_SECRET> to Ubuntu 20.04.2 LTS (GNU/Linux 5.8.0-1038-aws x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Tue Dec  6 23:08:28 UTC 2022

  System load:  0.05

### analysis: Writing IDS Rules (HTTP) (command 2)

Let's create IDS Rules for HTTP traffic! Navigate to the task folder. Use the given pcap file. Write rules to detect "all TCP port 80 traffic" packets in the given pcap file. What is the number of detected packets? Note: You must answer this question correctly before answering the rest of the questions in this task. You need to investigate inbound and outbound traffic on port 80. Writing two simple rules will help you. 328* Investigate the log file. What is the destination address of packet 63?

Documented artifact:
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-2 (HTTP)# ls
local.rules  mx-3.pcap  snort.log.1670370100

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-2 (HTTP)# sudo snort -dev -r snort.log.1670370100 -n 63

WARNING: No preprocessors configured for policy 0.
05/13-10:17:09.123830 FE:FF:20:00:01:00 -> 00:00:01:00:00:00 type:0x800 len:0x59A
{target_ip}:80 -> {target_ip}:3372 TCP TTL:47 TOS:0x0 ID:49312 IpLen:20 DgmLen:1420 DF
***A**** Seq: 0x114C66F0  Ack: 0x38AFFFF3  Win: 0x1920  TcpLen: 20
20 20 20 20 20 20 20 20 20 20 3C 61 20 68 72 65            
53 65 61 72 63 68 3A 3C 2F 61 3E 0A 09 09 20 20  Search:...  
3C 2F 64 69 76 3E 0A 09 20 20 20 20 20 20 20 20  ..        
3C 2F 74 64 3E 0A 09 20 20 20 20 20 20 20 20 3C  ..        ..          .       
20 20 20 20 20 20 20 20 20 20 20 3C 69 6E 70 75             <inpu
74 20 74 79 70 65 3D 22 74 65 78 74 22 20 73 69  t type="text" si
7A 65

### analysis: Writing IDS Rules (HTTP) (command 3)

Let's create IDS Rules for HTTP traffic! Navigate to the task folder. Use the given pcap file. Write rules to detect "all TCP port 80 traffic" packets in the given pcap file. What is the number of detected packets? Note: You must answer this question correctly before answering the rest of the questions in this task. You need to investigate inbound and outbound traffic on port 80. Writing two simple rules will help you. 328* Investigate the log file. What is the destination address of packet 63?

Documented artifact:
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-2 (HTTP)# sudo snort -dev -r snort.log.1670370100 -n 64

WARNING: No preprocessors configured for policy 0.
05/13-10:17:09.123830 FE:FF:20:00:01:00 -> 00:00:01:00:00:00 type:0x800 len:0x59A
{target_ip}:80 -> {target_ip}:3372 TCP TTL:47 TOS:0x0 ID:49312 IpLen:20 DgmLen:1420 DF
***A**** Seq: 0x114C66F0  Ack: 0x38AFFFF3  Win: 0x1920  TcpLen: 20
20 20 20 20 20 20 20 20 20 20 3C 61 20 68 72 65            
53 65 61 72 63 68 3A 3C 2F 61 3E 0A 09 09 20 20  Search:...  
3C 2F 64 69 76 3E 0A 09 20 20 20 20 20 20 20 20  ..        
3C 2F 74 64 3E 0A 09 20 20 20 20 20 20 20 20 3C  ..        ..          .       
20 20 20 20 20 20 20 20 20 20 20 3C 69 6E 70 75             ...  <

### analysis: Writing IDS Rules (FTP)

Let's create IDS Rules for FTP traffic! Navigate to the task folder. Use the given pcap file. Write rules to detect "all TCP port 21" traffic in the given pcap. What is the number of detected packets? You need to investigate inbound and outbound traffic on port 21. Writing two simple rules will help you. 614* Investigate the log file. What is the FTP service name? Microsoft FTP Service* Clear the previous log and alarm files. Deactivate/comment on the old rules. Write a rule to detect failed FTP

Documented artifact:
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-2 (HTTP)# cd ..
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files# ls
 Config-Samples  'TASK-3 (FTP)'  'TASK-5 (TorrentMetafile)'  'TASK-7 (MS17-10)'
'TASK-2 (HTTP)'  'TASK-4 (PNG)'  'TASK-6 (Troubleshooting)'  'TASK-8 (Log4j)'
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files# cd 'TASK-3 (FTP)'/
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-3 (FTP)# ls
ftp-png-gif.pcap  local.rules
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-3 (FTP)# nano local.rules 
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-3 (FTP)# cat local.rules 

# ----------------
# LOCAL RULES
# ----------------
# This file intentionally does not come with signatures.  Put your local
# additions here.
alert tcp any any <> any 21 (msg:"FTP traffic";sid:100001;rev:1;)
alert tcp any 21 <> any any (msg:"FTP traffic";sid:100002;rev:1;)

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exe

### analysis: Writing IDS Rules (FTP) (command 2)

Let's create IDS Rules for FTP traffic! Navigate to the task folder. Use the given pcap file. Write rules to detect "all TCP port 21" traffic in the given pcap. What is the number of detected packets? You need to investigate inbound and outbound traffic on port 21. Writing two simple rules will help you. 614* Investigate the log file. What is the FTP service name? Microsoft FTP Service* Clear the previous log and alarm files. Deactivate/comment on the old rules. Write a rule to detect failed FTP

Documented artifact:
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-3 (FTP)# sudo snort -r snort.log.1670372300 -dev -n 7

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-3 (FTP)# sudo snort -r snort.log.1670372300 -dev -n 7
Exiting after 7 packets
Running in packet dump mode

        --== Initializing Snort ==--
Initializing Output Plugins!
pcap DAQ configured to read-file.
Acquiring network traffic from "snort.log.1670372300".

        --== Initialization Complete ==--

   ,,_     -*> Snort!  00:0C:29:0F:71:A3 type:0x800 len:0x4A
{target_ip}:18157 -> {target_ip}:21 TCP TTL:128 TOS:0x0 ID:2432 IpLen:20 DgmLen:60 DF
******S* Seq: 0xE9CE

### analysis: Writing IDS Rules (FTP) (command 3)

Let's create IDS Rules for FTP traffic! Navigate to the task folder. Use the given pcap file. Write rules to detect "all TCP port 21" traffic in the given pcap. What is the number of detected packets? You need to investigate inbound and outbound traffic on port 21. Writing two simple rules will help you. 614* Investigate the log file. What is the FTP service name? Microsoft FTP Service* Clear the previous log and alarm files. Deactivate/comment on the old rules. Write a rule to detect failed FTP

Documented artifact:
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-3 (FTP)# ls
ftp-png-gif.pcap  local.rules  snort.log.1670372300
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-3 (FTP)# rm -r snort.log.1670372300 
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-3 (FTP)# nano local.rules 
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-3 (FTP)# cat local.rules 

# ----------------
# LOCAL RULES
# ----------------
# This file intentionally does not come with signatures.  Put your local
# additions here.
#alert tcp any any <> any 21 (msg:"FTP traffic";sid:100001;rev:1;)
#alert tcp any 21 <> any any (msg:"FTP traffic";sid:100002;rev:1;)
alert tcp any any <> any 21 (msg:"FTP Failed Login";content:"530"; sid:1000001;rev:1;)

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-3 (FTP)# sudo snort -c local.rules -A console -dev -l . -r ftp-png-gif.pcap 

Action Stats:
     Alerts:           41 (  9.739%)
     Logged:

### analysis: Writing IDS Rules (PNG)

Let's create IDS Rules for PNG files in the traffic! Navigate to the task folder. Use the given pcap file. Write a rule to detect the PNG file in the given pcap. Investigate the logs and identify the software name embedded in the packet. Adobe ImageRead* Clear the previous log and alarm files. Deactivate/comment on the old rule. Write a rule to detect the GIF file in the given pcap. Investigate the logs and identify the image format embedded in the packet. Check for the MIME type/Magic Number. G

Documented artifact:
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files# ls
 Config-Samples  'TASK-3 (FTP)'  'TASK-5 (TorrentMetafile)'  'TASK-7 (MS17-10)'
'TASK-2 (HTTP)'  'TASK-4 (PNG)'  'TASK-6 (Troubleshooting)'  'TASK-8 (Log4j)'
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files# cd 'TASK-4 (PNG)'/
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-4 (PNG)# ls
ftp-png-gif.pcap  local.rules
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-4 (PNG)# cat local.rules 

# ----------------
# LOCAL RULES
# ----------------
# This file intentionally does not come with signatures.  Put your local
# additions here.

alert icmp any any <> any any  (msg: "ICMP Packet Found"; sid: 100001; rev:1;)

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-4 (PNG)# cat local.rules 

# ----------------
# LOCAL RULES
# ----------------
# This file intentionally does not come with signatures.  Put your local
# additions here.

#alert icmp any any <> any any

### analysis: Writing IDS Rules (PNG) (command 2)

Let's create IDS Rules for PNG files in the traffic! Navigate to the task folder. Use the given pcap file. Write a rule to detect the PNG file in the given pcap. Investigate the logs and identify the software name embedded in the packet. Adobe ImageRead* Clear the previous log and alarm files. Deactivate/comment on the old rule. Write a rule to detect the GIF file in the given pcap. Investigate the logs and identify the image format embedded in the packet. Check for the MIME type/Magic Number. G

Documented artifact:
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-4 (PNG)# rm -r snort.log.1670376065 
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-4 (PNG)# nano local.rules 
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-4 (PNG)# cat local.rules 

# ----------------
# LOCAL RULES
# ----------------
# This file intentionally does not come with signatures.  Put your local
# additions here.

#alert icmp any any <> any any  (msg: "ICMP Packet Found"; sid: 100001; rev:1;)
#alert tcp any any <> any any (msg: "PNG Found";content:"PNG";sid:100001;rev:1;)
alert tcp any any <> any any (msg: "GIF Found";content:"GIF";sid:100001;rev:1;)

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-4 (PNG)# sudo snort -c local.rules -A console -dev -l . -r ftp-png-gif.pcap 

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-4 (PNG)# sudo snort -r snort.log.1670376656 -dev
Running in packet dump mode

        --== Initializing Snort ==

### analysis: Writing IDS Rules (Torrent Metafile)

Let's create IDS Rules for torrent metafiles in the traffic! Navigate to the task folder. Use the given pcap file. Write a rule to detect the torrent metafile in the given pcap. What is the number of detected packets? Torrent metafiles have a common name extension (.torrent). Try to filter the given pattern in the TCP traffic. 2* Investigate the log/alarm files. What is the name of the torrent application? bittorrent* Investigate the log/alarm files. What is the MIME (Multipurpose Internet Mail

Documented artifact:
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-4 (PNG)# cd ..
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files# ls
 Config-Samples  'TASK-3 (FTP)'  'TASK-5 (TorrentMetafile)'  'TASK-7 (MS17-10)'
'TASK-2 (HTTP)'  'TASK-4 (PNG)'  'TASK-6 (Troubleshooting)'  'TASK-8 (Log4j)'
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files# cd 'TASK-5 (TorrentMetafile)'/
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)# ls
local.rules  torrent.pcap
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)# nano local.rules 
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)# cat local.rules 

# ----------------
# LOCAL RULES
# ----------------
# This file intentionally does not come with signatures.  Put your local
# additions here.
alert tcp any any <> any any (msg:"Torrent is Here";content:".torrent";sid:100001;rev:1;)

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exe

### analysis: Writing IDS Rules (Torrent Metafile) (command 2)

Let's create IDS Rules for torrent metafiles in the traffic! Navigate to the task folder. Use the given pcap file. Write a rule to detect the torrent metafile in the given pcap. What is the number of detected packets? Torrent metafiles have a common name extension (.torrent). Try to filter the given pattern in the TCP traffic. 2* Investigate the log/alarm files. What is the name of the torrent application? bittorrent* Investigate the log/alarm files. What is the MIME (Multipurpose Internet Mail

Documented artifact:
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)# sudo snort -r snort.log.1670377922 -dev

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)# ls
local.rules  snort.log.1670377922  torrent.pcap
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-5 (TorrentMetafile)# sudo snort -r snort.log.1670377922 -dev
Running in packet dump mode

        --== Initializing Snort ==--
Initializing Output Plugins!
pcap DAQ configured to read-file.
Acquiring network traffic from "snort.log.1670377922".

        --== Initialization Complete ==--

   ,,_     -*> Snort!  BC:DF:20:00:01:00 type:0

### analysis: Troubleshooting Rule Syntax Errors

Let's troubleshoot rule syntax errors! In this section, you need to fix the syntax errors in the given rule files. You can test each ruleset with the following command structure; sudo snort -c local-X.rules -r mx-1.pcap -A console Fix the syntax error in local-1.rules file and make it work smoothly. What is the number of the detected packets? Spaces matters! 16* Fix the syntax error in local-2.rules file and make it work smoothly. What is the number of the detected packets? Don't forget the port

Documented artifact:
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files# ls
 Config-Samples  'TASK-3 (FTP)'  'TASK-5 (TorrentMetafile)'  'TASK-7 (MS17-10)'
'TASK-2 (HTTP)'  'TASK-4 (PNG)'  'TASK-6 (Troubleshooting)'  'TASK-8 (Log4j)'
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files# cd 'TASK-6 (Troubleshooting)'/
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-6 (Troubleshooting)# ls
local-1.rules  local-3.rules  local-5.rules  local-7.rules
local-2.rules  local-4.rules  local-6.rules  mx-1.pcap

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-6 (Troubleshooting)# cat local-1.rules 

# ----------------
# LOCAL RULES
# ----------------
# This file intentionally does not come with signatures.  Put your local
# additions here.

alert tcp any 3372 -> any any(msg: "Troubleshooting 1"; sid:1000001; rev:1;)

--repair--

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-6 (Troubleshooting)# cat local-1.rules 

# ----------------
# LOCAL R

### analysis: Troubleshooting Rule Syntax Errors (command 2)

Let's troubleshoot rule syntax errors! In this section, you need to fix the syntax errors in the given rule files. You can test each ruleset with the following command structure; sudo snort -c local-X.rules -r mx-1.pcap -A console Fix the syntax error in local-1.rules file and make it work smoothly. What is the number of the detected packets? Spaces matters! 16* Fix the syntax error in local-2.rules file and make it work smoothly. What is the number of the detected packets? Don't forget the port

Documented artifact:
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-6 (Troubleshooting)# nano local-2.rules 
root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-6 (Troubleshooting)# cat local-2.rules 

# ----------------
# LOCAL RULES
# ----------------
# This file intentionally does not come with signatures.  Put your local
# additions here.

alert icmp any any -> any any (msg: "Troubleshooting 2"; sid:1000001; rev:1;)

root@ip-10-10-135-44:/home/ubuntu/Desktop/Exercise-Files/TASK-6 (Troubleshooting)# sudo snort -c local-2.rules -r mx-1.pcap -A console

Action Stats:
     Alerts:           68 ( 59.130%)
     Logged:           68 ( 59.130%)
     Passed:            0 (  0.000%)
Limits:
      Match:            0
      Queue:            0
        Log:            0
      Event:            0
      Alert:            0
Verdicts:
      Allow:          115 (100.000%)
      Block:            0 (  0.000%)
    Replace:            0 (  0.000%)
  Whitelist:            0 (

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Snort Challenge - The Basics.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Snort%20Challenge%20-%20The%20Basics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
