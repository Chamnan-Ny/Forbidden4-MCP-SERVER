# Zeek Exercises

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B79CE452DD99A82`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Zeek Exercises.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Zeek%20Exercises.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

An alert triggered: "Anomalous DNS Activity". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the dns-tunneling.pcap file. Investigate the dns.log file. What is the number of DNS records linked to the IPv6 address? DNS "AAAA" records store IPV6 addresses. 320* Investigate the conn.log file. What is the longest connection duration? The "duration" value represents the connection time between two hosts. 9.420791* Investigate the dns.log file. Filter all unique DNS queries. What is the number of unique domain queries? You need to use the DNS query values for summarising and counting the number of unique domains. Ther

## Concept

An alert triggered: "Anomalous DNS Activity". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the dns-tunneling.pcap file. Investigate the dns.log file. What is the number of DNS records linked to the IPv6 address? DNS "AAAA" records store IPV6 addresses. 320* Investigate the conn.log file. What is the longest connection duration? The "duration" value represents the connection time between two hosts. 9.420791* Investigate the dns.log file. Filter all unique DNS queries. What is the number of unique domain queries? You need to use the DNS query values for summarising and counting the number of unique domains. Ther

## Objective

Reproduce the documented solution for Zeek Exercises and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Anomalous DNS
- Anomalous DNS (command 2)
- Anomalous DNS (command 3)
- Phishing

## Tools

nmap, netcat, file, wireshark, cyberchef

## Phases

### analysis: Anomalous DNS

An alert triggered: "Anomalous DNS Activity". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the dns-tunneling.pcap file. Investigate the dns.log file. What is the number of DNS records linked to the IPv6 address? DNS "AAAA" records store IPV6 addresses. 320* Investigate the conn.log file. What is the longest connection duration? The "duration" value represents the connection time between two hosts. 9.420791* Invest

Documented artifact:
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# ls
clear-logs.sh  dns-tunneling.pcap
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# zeekctl start
Warning: new zeek version detected (run the zeekctl "deploy" command)
starting zeek ...
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# zeekctl status
Warning: new zeek version detected (run the zeekctl "deploy" command)
Name         Type       Host          Status    Pid    Started
zeek         standalone localhost     running   2535   10 Dec 17:18:24

root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# zeek -Cr dns-tunneling.pcap 
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# ls
clear-logs.sh  dns-tunneling.pcap  http.log  packet_filter.log
conn.log       dns.log             ntp.log

root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# head dns.log 
#separator \x09
#set_separator	,

### analysis: Anomalous DNS (command 2)

An alert triggered: "Anomalous DNS Activity". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the dns-tunneling.pcap file. Investigate the dns.log file. What is the number of DNS records linked to the IPv6 address? DNS "AAAA" records store IPV6 addresses. 320* Investigate the conn.log file. What is the longest connection duration? The "duration" value represents the connection time between two hosts. 9.420791* Invest

Documented artifact:
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# head conn.log 
#separator \x09
#set_separator	,
#empty_field	(empty)
#unset_field	-
#path	conn
#open	2022-12-10-17-46-29
#fields	ts	uid	id.orig_h	id.orig_p	id.resp_h	id.resp_p	proto	service	duration	orig_bytes	resp_bytes	conn_state	local_orig	local_resp	missed_bytes	history	orig_pkts	orig_ip_bytes	resp_pkts	resp_ip_bytes	tunnel_parents

root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# cat conn.log | zeek-cut duration | sort -nr | sed -n "1p"
9.420791

### analysis: Anomalous DNS (command 3)

An alert triggered: "Anomalous DNS Activity". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the dns-tunneling.pcap file. Investigate the dns.log file. What is the number of DNS records linked to the IPv6 address? DNS "AAAA" records store IPV6 addresses. 320* Investigate the conn.log file. What is the longest connection duration? The "duration" value represents the connection time between two hosts. 9.420791* Invest

Documented artifact:
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# head dns.log
#separator \x09
#set_separator	,
#empty_field	(empty)
#unset_field	-
#path	dns
#open	2022-12-10-17-46-29
#fields	ts	uid	id.orig_h	id.orig_p	id.resp_h	id.resp_p	proto	trans_id	rtt	query	qclass	qclass_name	qtype	qtype_name	rcode	rcode_name	AATC	RD	RA	Z	answers	TTLs	rejected

root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# cat dns.log | zeek-cut query | rev | cut -d '.' -f 1-2 | rev | sort | uniq
_tcp.local
cisco-update.com
in-addr.arpa
ip6.arpa
rhodes.edu
ubuntu.com
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/anomalous-dns# cat dns.log | zeek-cut query | rev | cut -d '.' -f 1-2 | rev | sort | uniq |wc -l
6

### analysis: Phishing

An alert triggered: "Phishing Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the logs. What is the suspicious source address? Enter your answer in defanged format. Cyberchef can defang. 10[.]6[.]27[.]102* Investigate the http.log file. Which domain address were the malicious files downloaded from? Enter your answer in defanged format. Cyberchef can defang. smart-fax[.]com* Investigate the malicious documen

```text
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

### analysis: Phishing (command 2)

An alert triggered: "Phishing Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the logs. What is the suspicious source address? Enter your answer in defanged format. Cyberchef can defang. 10[.]6[.]27[.]102* Investigate the http.log file. Which domain address were the malicious files downloaded from? Enter your answer in defanged format. Cyberchef can defang. smart-fax[.]com* Investigate the malicious documen

```text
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

### analysis: Phishing (command 3)

An alert triggered: "Phishing Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the logs. What is the suspicious source address? Enter your answer in defanged format. Cyberchef can defang. 10[.]6[.]27[.]102* Investigate the http.log file. Which domain address were the malicious files downloaded from? Enter your answer in defanged format. Cyberchef can defang. smart-fax[.]com* Investigate the malicious documen

Documented artifact:
search smart-fax.com on virustotal

https://www.virustotal.com/gui/domain/smart-fax.com

then go to relations and follow link of .doc
 	Invoice&MSO-Request.doc 

then again go to relations

https://www.virustotal.com/gui/file/f808229aa516ba134889f81cd699b8d246d46d796b55e13bee87435889a054fb/relations
File type

VBA

### analysis: Log4J

An alert triggered: "Log4J Exploitation Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the log4shell.pcapng file with detection-log4j.zeek script. Investigate the signature.log file. What is the number of signature hits? 3* Investigate the http.log file. Which tool is used for scanning? User-agent info can help. nmap* Investigate the http.log file. What is the extension of the exploit file? Uri info can he

Documented artifact:
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# ls
clear-logs.sh  detection-log4j.zeek  log4shell.pcapng
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# cat detection-log4j.zeek 
# Load scan-NG Package!
@load /opt/zeek/share/zeek/site/cve-2021-44228

root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# zeek -Cr log4shell.pcapng detection-log4j.zeek 

root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# head signatures.log 
#separator \x09
#set_separator	,
#empty_field	(empty)
#unset_field	-
#path	signatures
#open	2022-12-10-18-49-29
#fields	ts	uid	src_addr	src_port	dst_addr	dst_port	note	sig_id	event_msg	sub_msg	sig_count	host_count

root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# cat signatures.log | zeek-cut uid | wc -l
3

### analysis: Log4J (command 2)

An alert triggered: "Log4J Exploitation Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the log4shell.pcapng file with detection-log4j.zeek script. Investigate the signature.log file. What is the number of signature hits? 3* Investigate the http.log file. Which tool is used for scanning? User-agent info can help. nmap* Investigate the http.log file. What is the extension of the exploit file? Uri info can he

Documented artifact:
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# head http.log 
#separator \x09
#set_separator	,
#empty_field	(empty)
#unset_field	-
#path	http
#open	2022-12-10-18-49-29
#fields	ts	uid	id.orig_h	id.orig_p	id.resp_h	id.resp_p	trans_depth	method	host	uri	referrer	version	user_agent	origin	request_body_len	response_body_len	status_code	status_msg	info_code	info_msg	tags	username	password	proxied	orig_fuids	orig_filenames	orig_mime_types	resp_fuids	resp_filenames	resp_mime_types

root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# cat http.log | zeek-cut user_agent | sed -n "10,12p"
${jndi:ldap://127.0.0.1:1389}
Mozilla/5.0 (compatible; Nmap Scripting Engine; https://nmap.org/book/nse.html)
Mozilla/5.0 (compatible; Nmap Scripting Engine; https://nmap.org/book/nse.html)

### analysis: Log4J (command 3)

An alert triggered: "Log4J Exploitation Attempt". The case was assigned to you. Inspect the PCAP and retrieve the artefacts to confirm this alert is a true positive. Investigate the log4shell.pcapng file with detection-log4j.zeek script. Investigate the signature.log file. What is the number of signature hits? 3* Investigate the http.log file. Which tool is used for scanning? User-agent info can help. nmap* Investigate the http.log file. What is the extension of the exploit file? Uri info can he

Documented artifact:
root@ip-10-10-49-209:/home/ubuntu/Desktop/Exercise-Files/log4j# head http.log 
#separator \x09
#set_separator	,
#empty_field	(empty)
#unset_field	-
#path	http
#open	2022-12-10-18-49-29
#fields	ts	uid	id.orig_h	id.orig_p	id.resp_h	id.resp_p	trans_depth	method	host	uri	referrer	version	user_agent	origin	request_body_len	response_body_len	status_code	status_msg	info_code	info_msg	tags	username	password	proxied	orig_fuids	orig_filenames	orig_mime_types	resp_fuids	resp_filenames	resp_mime_types
#types	time	string	addr	port	addr	port	count	string	string	string	string	string	string	string	count	count	count	string	count	string	set[enum]	string	string	set[string]	vector[string]	vector[string]	vector[string]	vector[string]	vector[string]	vector[string]
1640023505.960608	C1Azru1VLUo3ZiDC33	{target_ip}	60314	{target_ip}	8080	1	GET	127.0.0.1:8080	/	-1.1	SecurityNik Testing	-	0	91	400	(empty)	-	-	(empty)	-	-	-	-	-	-Fq5jbu3EpCk5tV3f18	-	text/json
1640023652.119439	CEcjx737MVaGy

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Zeek Exercises.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Zeek%20Exercises.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
