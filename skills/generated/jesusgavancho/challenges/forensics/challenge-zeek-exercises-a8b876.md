---
id: challenge-zeek-exercises-a8b876
name: Zeek Exercises
description: An alert triggered: "Anomalous DNS Activity". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the dns-tunneling.pcap file. Investigate the dns.log file. What is the number of DNS records linked to the IPv6 address? DNS "AAAA" records store IPV6 addresses. 320* Investigate the conn.log file. What is the longest connection duration? The "duration" value represents the connection time between two hosts. 9.420791* Investigate the dns.log file. Filter all unique DNS queries. What is the number of unique domain queries? 
category: forensics
triggers: [zeek exercises, network_forensics, unknown, zeek, exercises]
tools: [nmap, netcat, file, wireshark, cyberchef]
artifacts: [.pcap, .log, .pcapng, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-3acd14e863ad
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Zeek Exercises

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-3acd14e863ad.json` (`TECH-2B79CE452DD99A82`)
**Source validation:** `imported`

## When to use

- Zeek Exercises
- network_forensics
- Unknown

## Steps

### 1. Anomalous DNS

An alert triggered: "Anomalous DNS Activity". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the dns-tunneling.pcap file. Investigate the dns.log file. What is the number of DNS records linked to the IPv6 address? DNS "AAAA" records store IPV6 addresses. 320* Investigate the conn.log file. What is the longest connection duration? The "duration" value represents the connection time between two hosts. 9.420791* Invest Documented artifact: root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# ls clear-logs.sh dns-tunneling.pcap root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# zeekctl start Warning: new zeek version detected (run the zeekctl "deploy" command) starting zeek ... root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# zeekctl status Warning: new zeek version detected (run the zeekctl "deploy" command) Name Type Host Status Pid Started zeek 

### 2. Anomalous DNS (command 2)

An alert triggered: "Anomalous DNS Activity". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the dns-tunneling.pcap file. Investigate the dns.log file. What is the number of DNS records linked to the IPv6 address? DNS "AAAA" records store IPV6 addresses. 320* Investigate the conn.log file. What is the longest connection duration? The "duration" value represents the connection time between two hosts. 9.420791* Invest Documented artifact: root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# head conn.log #separator \x09 #set_separator , #empty_field (empty) #unset_field - #path conn #open 2022-12-10-17-46-29 #fields ts uid id.orig_h id.orig_p id.resp_h id.resp_p proto service duration orig_bytes resp_bytes conn_state local_orig local_resp missed_bytes history orig_pkts orig_ip_bytes resp_pkts resp_ip_bytes tunnel_parents root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dn

### 3. Anomalous DNS (command 3)

An alert triggered: "Anomalous DNS Activity". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the dns-tunneling.pcap file. Investigate the dns.log file. What is the number of DNS records linked to the IPv6 address? DNS "AAAA" records store IPV6 addresses. 320* Investigate the conn.log file. What is the longest connection duration? The "duration" value represents the connection time between two hosts. 9.420791* Invest Documented artifact: root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# head dns.log #separator \x09 #set_separator , #empty_field (empty) #unset_field - #path dns #open 2022-12-10-17-46-29 #fields ts uid id.orig_h id.orig_p id.resp_h id.resp_p proto trans_id rtt query qclass qclass_name qtype qtype_name rcode rcode_name AATC RD RA Z answers TTLs rejected root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# cat dns.log | zeek-cut query | rev | cut -d '.' 

### 4. Phishing

An alert triggered: "Phishing Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the logs. What is the suspicious source address? Enter your answer in defanged format. Cyberchef can defang. 10[.]6[.]27[.]102* Investigate the http.log file. Which domain address were the malicious files downloaded from? Enter your answer in defanged format. Cyberchef can defang. smart-fax[.]com* Investigate the malicious documen

```bash
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/phishing# zeek -Cr phishing.pcap 
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/phishing# ls
clear-logs.sh  file-extract-demo.zeek  packet_filter.log
conn.log       files.log               pe.log
dhcp.log       hash-demo.zeek          phishing.pcap
dns.log        http.log

root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/phishing# head conn.log 
#separator \x09
#set_separator	,
#empty_field	(empty)
#unset_field	-
#path	conn
#open	2022-12-10-18-25-03
#fields	ts	uid	id.orig_h	id.orig_p	id.resp_h	id.resp_p	proto	service	duration	orig_bytes	resp_bytes	conn_state	local_orig	local_resp	missed_bytes	history	orig_pkts	orig_ip_bytes	resp_pkts	resp_ip_bytes	tunnel_parents

root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/phishing# cat conn.log | zeek-cut id.orig_h | sed -n "1p"
{target_ip}

defanging ip with cyberchef

10[.]6[.]27[.]102
```

### 5. Phishing (command 2)

An alert triggered: "Phishing Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the logs. What is the suspicious source address? Enter your answer in defanged format. Cyberchef can defang. 10[.]6[.]27[.]102* Investigate the http.log file. Which domain address were the malicious files downloaded from? Enter your answer in defanged format. Cyberchef can defang. smart-fax[.]com* Investigate the malicious documen

```bash
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/phishing# head http.log 
#separator \x09
#set_separator	,
#empty_field	(empty)
#unset_field	-
#path	http
#open	2022-12-10-18-25-03
#fields	ts	uid	id.orig_h	id.orig_p	id.resp_h	id.resp_p	trans_depth	method	host	uri	referrer	version	user_agent	origin	request_body_len	response_body_len	status_code	status_msg	info_code	info_msg	tags	username	password	proxied	orig_fuids	orig_filenames	orig_mime_types	resp_fuids	resp_filenames	resp_mime_types

root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/phishing# cat http.log | zeek-cut uri host
/ncsi.txt	www.msftncsi.com
/Documents/Invoice&MSO-Request.doc	smart-fax.com
/knr.exe	smart-fax.com

defanging url with cyberchef
```

### 6. Phishing (command 3)

An alert triggered: "Phishing Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the logs. What is the suspicious source address? Enter your answer in defanged format. Cyberchef can defang. 10[.]6[.]27[.]102* Investigate the http.log file. Which domain address were the malicious files downloaded from? Enter your answer in defanged format. Cyberchef can defang. smart-fax[.]com* Investigate the malicious documen Documented artifact: search smart-fax.com on virustotal https://www.virustotal.com/gui/domain/smart-fax.com then go to relations and follow link of .doc Invoice&MSO-Request.doc then again go to relations https://www.virustotal.com/gui/file/f808229aa516ba134889f81cd699b8d246d46d796b55e13bee87435889a054fb/relations File type VBA

### 7. Log4J

An alert triggered: "Log4J Exploitation Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the log4shell.pcapng file with detection-log4j.zeek script. Investigate the signature.log file. What is the number of signature hits? 3* Investigate the http.log file. Which tool is used for scanning? User-agent info can help. nmap* Investigate the http.log file. What is the extension of the exploit file? Uri info can he Documented artifact: root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# ls clear-logs.sh detection-log4j.zeek log4shell.pcapng root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# cat detection-log4j.zeek # Load scan-NG Package! @load /opt/zeek/share/zeek/site/cve-2021-44228 root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# zeek -Cr log4shell.pcapng detection-log4j.zeek root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# head signatures.log #sep

### 8. Log4J (command 2)

An alert triggered: "Log4J Exploitation Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the log4shell.pcapng file with detection-log4j.zeek script. Investigate the signature.log file. What is the number of signature hits? 3* Investigate the http.log file. Which tool is used for scanning? User-agent info can help. nmap* Investigate the http.log file. What is the extension of the exploit file? Uri info can he Documented artifact: root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# head http.log #separator \x09 #set_separator , #empty_field (empty) #unset_field - #path http #open 2022-12-10-18-49-29 #fields ts uid id.orig_h id.orig_p id.resp_h id.resp_p trans_depth method host uri referrer version user_agent origin request_body_len response_body_len status_code status_msg info_code info_msg tags username password proxied orig_fuids orig_filenames orig_mime_types resp_fuids resp_filenames 

### 9. Log4J (command 3)

An alert triggered: "Log4J Exploitation Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the log4shell.pcapng file with detection-log4j.zeek script. Investigate the signature.log file. What is the number of signature hits? 3* Investigate the http.log file. Which tool is used for scanning? User-agent info can help. nmap* Investigate the http.log file. What is the extension of the exploit file? Uri info can he Documented artifact: root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# head http.log #separator \x09 #set_separator , #empty_field (empty) #unset_field - #path http #open 2022-12-10-18-49-29 #fields ts uid id.orig_h id.orig_p id.resp_h id.resp_p trans_depth method host uri referrer version user_agent origin request_body_len response_body_len status_code status_msg info_code info_msg tags username password proxied orig_fuids orig_filenames orig_mime_types resp_fuids resp_filenames 

## Placeholders to review

`MSO`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
