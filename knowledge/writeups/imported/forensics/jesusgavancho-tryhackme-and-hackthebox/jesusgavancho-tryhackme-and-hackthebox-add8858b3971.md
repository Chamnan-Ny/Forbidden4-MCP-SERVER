# Load intelligence framework!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D85AEB416EB47A1`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Zeek.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Zeek.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Zeek (formerly Bro) is an open-source and commercial network monitoring tool (traffic analyser). https://docs.zeek.org/en/master/about.html The official description; "Zeek (formerly Bro) is the world's leading platform for network security monitoring. Flexible, open-source, and powered by defenders." "Zeek is a passive, open-source network traffic analyser. Many operators use Zeek as a network security monitor (NSM) to support suspicious or malicious activity investigations. Zeek also supports a wide range of traffic analysis tasks beyond the security domain, including performance measurement and troubleshooting." The room aims to provide a general network monitoring overview and work with Z

## Concept

Zeek (formerly Bro) is an open-source and commercial network monitoring tool (traffic analyser). https://docs.zeek.org/en/master/about.html The official description; "Zeek (formerly Bro) is the world's leading platform for network security monitoring. Flexible, open-source, and powered by defenders." "Zeek is a passive, open-source network traffic analyser. Many operators use Zeek as a network security monitor (NSM) to support suspicious or malicious activity investigations. Zeek also supports a wide range of traffic analysis tasks beyond the security domain, including performance measurement and troubleshooting." The room aims to provide a general network monitoring overview and work with Z

## Objective

Reproduce the documented solution for Load intelligence framework! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Network Security Monitoring and Zeek
- Zeek Logs
- CLI Kung-Fu Recall: Processing Zeek Logs
- CLI Kung-Fu Recall: Processing Zeek Logs (command 2)

## Tools

strings, file, wireshark, tshark, tcpdump, git, responder, dig

## Phases

### analysis: Network Security Monitoring and Zeek

Introduction to Network Monitoring Approaches Network monitoring is a set of management actions to watch/continuously overview and optionally save the network traffic for further investigation. This action aims to detect and reduce network problems, improve performance, and in some cases, increase overall productivity. It is a main part of the daily IT/SOC operations and differs from Network Security Monitoring (NSM) in its purpose. Network Monitoring Network monitoring is highly focused on IT a

Documented artifact:
ZeekControl Module

           
root@ubuntu$ zeek -C -r sample.pcap 

root@ubuntu$ ls -l
-rw-r--r-- 1 ubuntu ubuntu  11366 Mar 13 20:45 conn.log
-rw-r--r-- 1 ubuntu ubuntu    763 Mar 13 20:45 dhcp.log
-rw-r--r-- 1 ubuntu ubuntu   2918 Mar 13 20:45 dns.log
-rw-r--r-- 1 ubuntu ubuntu    254 Mar 13 20:45 packet_filter.log

**Expected:** ZeekControl Module

           
root@ubuntu$ zeekctl
Welcome to ZeekControl 2.X.0
[ZeekControl] > status
Name         Type       Host          Status    Pid    Started
zeek         standalone localhost     stopped
[ZeekControl] > start
starting zeek ...
[ZeekControl] > status
Name         Type       Host          Status    Pid    Started
zeek         standalone localhost     running   2541   13 Mar 18:25:08
[ZeekControl] > stop
stopping zeek ...
[ZeekControl] > status
Name         Type       Host          Status    Pid    Started
zeek         standalone localhost     stopped
...
┌──(kali㉿kali)-[~]
└─$ mkpasswd -m sha-512 Password1234
$6$7aBBZsevrBf.kiTO$0T07Csq8zn0jvUNe5eT4LmHR2jwMR1ObSraOtop4ZQ3O/bf1bCLLR0EQLmqd8rSnoncfXM4CTOybHNRrGI7ZB/

ubuntu@ip-10-10-201-211:~$ sudo su
root@ip-10-10-201-211:/home/ubuntu# nano /etc/shadow
root@ip-10-10-201-211:/home/ubuntu# cat /etc/shadow

ubuntu:$6$7aBBZsevrBf.kiTO$0T07Csq8zn0jvUNe5eT4LmHR2jwMR1ObSraOtop4ZQ3O/bf1bCLLR0EQLmqd8rSnoncfXM4CTOybHNRrGI7ZB/:19050:0:99999:7:::

cannot 

root@ip-10-10-201-211:/home/ubuntu/Desktop/Exercise-Files# cd TASK-2
root@ip-10-10-201-211:/home/ubuntu/Desktop/Exercise-Files/TASK-2# ls
clear-logs.sh  sample.pcap
r

### analysis: Zeek Logs

Zeek Logs Zeek generates log files according to the traffic data. You will have logs for every connection in the wire, including the application level protocols and fields. Zeek is capable of identifying 50+ logs and categorising them into seven categories. Zeek logs are well structured and tab-separated ASCII files, so reading and processing them is easy but requires effort. You should be familiar with networking and protocols to correlate the logs in an investigation, know where to focus, and

Documented artifact:
zeek-cut usage example

           
root@ubuntu$ cat conn.log 
...
#fields	ts	uid	id.orig_h	id.orig_p	id.resp_h	id.resp_p	proto	service	duration	orig_bytes	resp_bytes	conn_state	local_orig	local_resp	missed_bytes	history	orig_pkts	orig_ip_bytes	resp_pkts	resp_ip_bytes	tunnel_parents
#types	time	string	addr	port	addr	port	enum	string	interval	count	count	string	bool	bool	count	string	count	count	count	count	set[string]
1488571051.943250	CTMFXm1AcIsSnq2Ric	{target_ip}	51153	{target_ip}	53	udp	dns	0.001263	36	106	SF	-	-0	Dd	1	64	1	134	-
1488571038.380901	CLsSsA3HLB2N6uJwW	{target_ip}	50080	{target_ip}	514	udp	-	0.000505	234	0	S0	-	-0	D	2	290	0	0	-

root@ubuntu$ cat conn.log | zeek-cut uid proto id.orig_h id.orig_p id.resp_h id.resp_p 
CTMFXm1AcIsSnq2Ric	udp	{target_ip}	51153	{target_ip}	53
CLsSsA3HLB2N6uJwW	udp	{target_ip}	50080	{target_ip}	514

**Expected:** root@ip-10-10-201-211:/home/ubuntu/Desktop/Exercise-Files/TASK-2# cd ../TASK-3/
root@ip-10-10-201-211:/home/ubuntu/Desktop/Exercise-Files/TASK-3# ls
clear-logs.sh  sample.pcap

You have new mail in /var/mail/root

let's see the email

root@ip-10-10-201-211:/var/mail# cat root
From root@tryhackme.eu-west-1.compute.internal  Thu Dec  8 19:00:06 2022
Return-Path: 
X-Original-To: root@localhost
Delivered-To: root@localhost
Received: by tryhackme.eu-west-1.compute.internal (Postfix, from userid 0)
	id 66341138811; Thu,  8 Dec 2022 19:00:06 +0000 (UTC)
From: Zeek 
Subject: [Zeek] Connection summary from 18:30:43-19:00:00
To: root@localhost
User-Agent: ZeekControl 2.4.0
Message-Id: 
Date: Thu,  8 Dec 2022 19:00:06 +0000 (UTC)

>== Total === 2022-12-08-18-28-53 - 2022-12-08-18-43-53
   - Connections  23.0 - Payload 251.4k - 
     Ports        | Sources

### analysis: CLI Kung-Fu Recall: Processing Zeek Logs

CLI Kung-Fu Recall: Processing Zeek Logs Graphical User Interfaces (GUI) are handy and good for accomplishing tasks and processing information quickly. There are multiple advantages of GUIs, especially when processing the information visually. However, when processing massive amounts of data, GUIs are not stable and as effective as the CLI (Command Line Interface) tools. The critical point is: What if there is no "function/button/feature" for what you want to find/view/extract? Having the power

Documented artifact:
Category
	Command Purpose and Usage 
	Category
	Command Purpose and Usage 
Basics
	

View the command history:
ubuntu@ubuntu$ history

Execute the 10th command in history:
ubuntu@ubuntu$ !10

Execute the previous command:
ubuntu@ubuntu$ !!
	Read File	

Read sample.txt file:
ubuntu@ubuntu$ cat sample.txt

Read the first 10 lines of the file:
ubuntu@ubuntu$ head sample.txt

Read the last 10 lines of the file:
ubuntu@ubuntu$ tail sample.txt

Find
&
Filter
	

Cut the 1st field:
ubuntu@ubuntu$ cat test.txt | cut -f 1

Cut the 1st column:
ubuntu@ubuntu$ cat test.txt | cut -c1

Filter specific keywords:
ubuntu@ubuntu$ cat test.txt | grep 'keywords'

Sort outputs alphabetically:
ubuntu@ubuntu$ cat test.txt | sort

Sort outputs numerically:
ubuntu@ubuntu$ cat test.txt | sort -n

Eliminate duplicate lines:
ubuntu@ubuntu$ cat test.txt | uniq

Count line numbers:
ubuntu@ubuntu$ cat test.txt | wc -l

Show line numbers
ubuntu@ubuntu$ cat test.txt | nl
	Advanced
	

Print line 11

### analysis: CLI Kung-Fu Recall: Processing Zeek Logs (command 2)

CLI Kung-Fu Recall: Processing Zeek Logs Graphical User Interfaces (GUI) are handy and good for accomplishing tasks and processing information quickly. There are multiple advantages of GUIs, especially when processing the information visually. However, when processing massive amounts of data, GUIs are not stable and as effective as the CLI (Command Line Interface) tools. The critical point is: What if there is no "function/button/feature" for what you want to find/view/extract? Having the power

Documented artifact:
practicing

                                                                                             
┌──(kali㉿kali)-[~]
└─$ history  

 2018  sort zeek_test | uniq -u | wc -l
 2019  sort zeek_test | uniq | wc -l
                                                                                             
┌──(kali㉿kali)-[~]
└─$ !2019
                                                                                             
┌──(kali㉿kali)-[~]
└─$ sort zeek_test | uniq | wc -l
2
                                                                                             
┌──(kali㉿kali)-[~]
└─$ !!
                                                                                             
┌──(kali㉿kali)-[~]
└─$ sort zeek_test | uniq | wc -l
2
                                                                                             
┌──(kali㉿kali)-[~]
└─$ head zeek_test 
blog.webernetz.net
blog.webernetz.net
blog.webernetz.net
blog.webernetz.net
blog.webern

### analysis: Zeek Signatures

Zeek Signatures Zeek supports signatures to have rules and event correlations to find noteworthy activities on the network. Zeek signatures use low-level pattern matching and cover conditions similar to Snort rules. Unlike Snort rules, Zeek rules are not the primary event detection point. Zeek has a scripting language and can chain multiple events to find an event of interest. We focus on the signatures in this task, and then we will focus on Zeek scripting in the following tasks. Zeek signature

Documented artifact:
Run Zeek with signature file

           
ubuntu@ubuntu$ zeek -C -r sample.pcap -s sample.sig

**Expected:** root@ip-10-10-51-220:/home/ubuntu/Desktop/Exercise-Files/TASK-5/http# cat signatures.log | zeek-cut src_port dest_port sig_id event_msg
38706		http-password	{target_ip}: Cleartext Password Found!
38712		http-password	{target_ip}: Cleartext Password Found!
...
root@ip-10-10-51-220:/home/ubuntu/Desktop/Exercise-Files/TASK-5/http# cat conn.log  | zeek-cut orig_pkts resp_pkts id.orig_p | grep "38706"
11	9	38706

### analysis: Zeek Signatures (command 2)

Zeek Signatures Zeek supports signatures to have rules and event correlations to find noteworthy activities on the network. Zeek signatures use low-level pattern matching and cover conditions similar to Snort rules. Unlike Snort rules, Zeek rules are not the primary event detection point. Zeek has a scripting language and can chain multiple events to find an event of interest. We focus on the signatures in this task, and then we will focus on Zeek scripting in the following tasks. Zeek signature

Documented artifact:
Sample Signature

           
signature http-password {
     ip-proto == tcp
     dst_port == 80
     payload /.*password.*/
     event "Cleartext Password Found!"
}

# signature: Signature name.
# ip-proto: Filtering TCP connection.
# dst-port: Filtering destination port 80.
# payload: Filtering the "password" phrase.
# event: Signature match message.

**Expected:** root@ip-10-10-51-220:/home/ubuntu/Desktop/Exercise-Files/TASK-5/http# cat signatures.log | zeek-cut src_port dest_port sig_id event_msg
38706		http-password	{target_ip}: Cleartext Password Found!
38712		http-password	{target_ip}: Cleartext Password Found!
...
root@ip-10-10-51-220:/home/ubuntu/Desktop/Exercise-Files/TASK-5/http# cat conn.log  | zeek-cut orig_pkts resp_pkts id.orig_p | grep "38706"
11	9	38706

### analysis: Zeek Signatures (command 3)

Zeek Signatures Zeek supports signatures to have rules and event correlations to find noteworthy activities on the network. Zeek signatures use low-level pattern matching and cover conditions similar to Snort rules. Unlike Snort rules, Zeek rules are not the primary event detection point. Zeek has a scripting language and can chain multiple events to find an event of interest. We focus on the signatures in this task, and then we will focus on Zeek scripting in the following tasks. Zeek signature

Documented artifact:
Signature Usage and Log Analysis

           
ubuntu@ubuntu$ zeek -C -r http.pcap -s http-password.sig 
ubuntu@ubuntu$ ls
clear-logs.sh  conn.log  files.log  http-password.sig  http.log  http.pcap  notice.log  packet_filter.log  signatures.log

ubuntu@ubuntu$ cat notice.log  | zeek-cut id.orig_h id.resp_h msg 
{target_ip}	{target_ip}	{target_ip}: Cleartext Password Found!
{target_ip}	{target_ip}	{target_ip}: Cleartext Password Found!

ubuntu@ubuntu$ cat signatures.log | zeek-cut src_addr dest_addr sig_id event_msg 
{target_ip}		http-password	{target_ip}: Cleartext Password Found!
{target_ip}		http-password	{target_ip}: Cleartext Password Found!

**Expected:** root@ip-10-10-51-220:/home/ubuntu/Desktop/Exercise-Files/TASK-5/http# cat signatures.log | zeek-cut src_port dest_port sig_id event_msg
38706		http-password	{target_ip}: Cleartext Password Found!
38712		http-password	{target_ip}: Cleartext Password Found!
...
root@ip-10-10-51-220:/home/ubuntu/Desktop/Exercise-Files/TASK-5/http# cat conn.log  | zeek-cut orig_pkts resp_pkts id.orig_p | grep "38706"
11	9	38706

### analysis: Zeek Scripts | Fundamentals

Zeek Scripts Zeek has its own event-driven scripting language, which is as powerful as high-level languages and allows us to investigate and correlate the detected events. Since it is as capable as high-level programming languages, you will need to spend time on Zeek scripting language in order to become proficient. In this room, we will cover the basics of Zeek scripting to help you understand, modify and create basic scripts. Note that scripts can be used to apply a policy and in this case, th

Documented artifact:
running Zeek with signature

           
ubuntu@ubuntu$ zeek -C -r sample.pcap -s sample.sig

**Expected:** root@ip-10-10-18-177:/home/ubuntu/Desktop/Exercise-Files/TASK-6/bigflow# cat dhcp.log | zeek-cut domain
jaalam.net

### analysis: Zeek Scripts | Fundamentals (command 2)

Zeek Scripts Zeek has its own event-driven scripting language, which is as powerful as high-level languages and allows us to investigate and correlate the detected events. Since it is as capable as high-level programming languages, you will need to spend time on Zeek scripting language in order to become proficient. In this room, we will cover the basics of Zeek scripting to help you understand, modify and create basic scripts. Note that scripts can be used to apply a policy and in this case, th

Documented artifact:
extracting hostnames with tcpdump and tshark

           
ubuntu@ubuntu$ sudo tcpdump -ntr smallFlows.pcap port 67 or port 68 -e -vv | grep 'Hostname Option' | awk -F: '{print $2}' | sort -nr | uniq | nl
     1	 "vinlap01"
     2	 "student01-PC"
ubuntu@ubuntu$ tshark -V -r smallFlows.pcap -Y "udp.port==67 or udp.port==68" -T fields -e dhcp.option.hostname | nl | awk NF
     1	student01-PC
     2	vinlap01

**Expected:** root@ip-10-10-18-177:/home/ubuntu/Desktop/Exercise-Files/TASK-6/bigflow# cat dhcp.log | zeek-cut domain
jaalam.net

### analysis: Zeek Scripts | Fundamentals (command 3)

Zeek Scripts Zeek has its own event-driven scripting language, which is as powerful as high-level languages and allows us to investigate and correlate the detected events. Since it is as capable as high-level programming languages, you will need to spend time on Zeek scripting language in order to become proficient. In this room, we will cover the basics of Zeek scripting to help you understand, modify and create basic scripts. Note that scripts can be used to apply a policy and in this case, th

Documented artifact:
Sample Script

           
event dhcp_message (c: connection, is_orig: bool, msg: DHCP::Msg, options: DHCP::Options)
{
print options$host_name;
}

**Expected:** root@ip-10-10-18-177:/home/ubuntu/Desktop/Exercise-Files/TASK-6/bigflow# cat dhcp.log | zeek-cut domain
jaalam.net

### analysis: Zeek Scripts | Scripts and Signatures

Scripts 101 | Write Basic Scripts Scripts contain operators, types, attributes, declarations and statements, and directives. Let's look at a simple example event called "zeek_init" and "zeek_done". These events work once the Zeek process starts and stops. Note that these events don't have parameters, and some events will require parameters. Run Zeek with the script The above output shows how the script works and provides messages on the terminal. Zeek will create logs in the working directory se

Documented artifact:
Sample Script

           
event zeek_init()
    {
     print ("Started Zeek!");
    }
event zeek_done()
    {
    print ("Stopped Zeek!");
    }

# zeek_init: Do actions once Zeek starts its process.
# zeek_done: Do activities once Zeek finishes its process.
# print: Prompt a message on the terminal.

**Expected:** Run Zeek with a script

           
ubuntu@ubuntu$ zeek -C -r sample.pcap 102.zeek 
[id=[orig_h={target_ip}, orig_p=123/udp, resp_h={target_ip}, resp_p=123/udp], orig=[size=48, state=1, num_pkts=0, num_bytes_ip=0, flow_label=0, l2_addr=00:16:47:df:e7:c1], resp=[size=0, state=0, num_pkts=0, num_bytes_ip=0, flow_label=0, l2_addr=00:00:0c:9f:f0:79], start_time=1488571365.706238, duration=0 secs, service={}, history=D, uid=CajwDY2vSUtLkztAc, tunnel=, vlan=121, inner_vlan=, dpd=, dpd_state=, removal_hooks=, conn=, extract_orig=F, extract_resp=F, thresholds=, dce_rpc=, dce_rpc_state=, dce_rpc_backing=, dhcp=, dnp3=, dns=, dns_state=, ftp=, ftp_data_reuse=F, ssl=, http=, http_state=, irc=, krb=, modbus=, mysql=, ntlm=, ntp=, radius=, rdp=, rfb=, sip=, sip_state=, snmp=, smb_state=, smtp=, smtp_state=, socks=, ssh=, syslog=]
...
root@ip-10-10-18-177:/home/ubuntu/Desktop/Exercise-Files/TASK-7/201# cat signatures.log | zeek-cut sub_msg | grep 'administrator' | wc -l
731

### analysis: Zeek Scripts | Scripts and Signatures (command 2)

Scripts 101 | Write Basic Scripts Scripts contain operators, types, attributes, declarations and statements, and directives. Let's look at a simple example event called "zeek_init" and "zeek_done". These events work once the Zeek process starts and stops. Note that these events don't have parameters, and some events will require parameters. Run Zeek with the script The above output shows how the script works and provides messages on the terminal. Zeek will create logs in the working directory se

Documented artifact:
Run Zeek with a script

           
ubuntu@ubuntu$ zeek -C -r sample.pcap 101.zeek 
Started Zeek!
Stopped Zeek!

**Expected:** Run Zeek with a script

           
ubuntu@ubuntu$ zeek -C -r sample.pcap 102.zeek 
[id=[orig_h={target_ip}, orig_p=123/udp, resp_h={target_ip}, resp_p=123/udp], orig=[size=48, state=1, num_pkts=0, num_bytes_ip=0, flow_label=0, l2_addr=00:16:47:df:e7:c1], resp=[size=0, state=0, num_pkts=0, num_bytes_ip=0, flow_label=0, l2_addr=00:00:0c:9f:f0:79], start_time=1488571365.706238, duration=0 secs, service={}, history=D, uid=CajwDY2vSUtLkztAc, tunnel=, vlan=121, inner_vlan=, dpd=, dpd_state=, removal_hooks=, conn=, extract_orig=F, extract_resp=F, thresholds=, dce_rpc=, dce_rpc_state=, dce_rpc_backing=, dhcp=, dnp3=, dns=, dns_state=, ftp=, ftp_data_reuse=F, ssl=, http=, http_state=, irc=, krb=, modbus=, mysql=, ntlm=, ntp=, radius=, rdp=, rfb=, sip=, sip_state=, snmp=, smb_state=, smtp=, smtp_state=, socks=, ssh=, syslog=]
...
root@ip-10-10-18-177:/home/ubuntu/Desktop/Exercise-Files/TASK-7/201# cat signatures.log | zeek-cut sub_msg | grep 'administrator' | wc -l
731

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Zeek.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Zeek.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
