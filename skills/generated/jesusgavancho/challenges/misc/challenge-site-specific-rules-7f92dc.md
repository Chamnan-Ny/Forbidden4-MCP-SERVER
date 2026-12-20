---
id: challenge-site-specific-rules-7f92dc
name: site specific rules
description: This room expects you to be familiar with basic Linux command-line functionalities like general system navigation and Network fundamentals (ports, protocols and traffic data). The room aims to encourage you to start working with Snort to analyse live and captured traffic. Before joining this room, we suggest completing the 'Network Fundamentals' module. If you have general knowledge of network basics and Linux fundamentals, you will be ready to begin! If you feel you need assistance in the Linux command line, you can always refer to our "Linux Fundamentals" rooms (here 1 2 3); SNORT is an open
category: misc
triggers: [site specific rules, ai_prompt_injection, unknown, site, specific, rules]
tools: [netcat, file, foremost, wireshark, tcpdump, john]
artifacts: [.conf, .log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-792590a4451c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# site specific rules

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-792590a4451c.json` (`TECH-EC8FBBC0117BD3D3`)
**Source validation:** `imported`

## When to use

- site specific rules
- ai_prompt_injection
- Unknown

## Steps

### 1. Interactive Material and VM

Once the machine had fully started, you will see a folder named "Task-Exercises" on the Desktop. Each exercise has an individual folder and files; use them accordingly to the questions. Everything you need is located under the "Task-Exercises" folder. There are two sub-folders available; Config-Sample - Sample configuration and rule files. These files are provided to show what the configuration files look like. Installed Snort instance doesn't use them, so feel free to practice and modify them. Documented artifact: executing the traffic generator script user@ubuntu$ sudo ./traffic-generator.sh

**Expected:** wx------ 2 ubuntu ubuntu 4.0K Jan 6 2022 Config-Sample drwx------ 7 ubuntu ubuntu 4.0K Feb 4 2022 Exercise-Files -rwxrwxr-x 1 ubuntu ubuntu 1.7K Jan 10 2022 traffic-generator.sh ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ ./. ./ .easy.sh ../ .traffic-generator-source/ ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ ./.easy.sh Too Easy!

### 2. First Interaction with Snort

The First Interaction with Snort First, let's verify snort is installed. The following command will show you the instance version. Before getting your hands dirty, we should ensure our configuration file is valid. Here "-T" is used for testing configuration, and "-c" is identifying the configuration file (snort.conf). Note that it is possible to use an additional configuration file by pointing it with "-c". Once we use a configuration file, snort got much more power! The configuration file is an Documented artifact: version check user@ubuntu$ snort -V ,,_ -*> Snort! <*- o" )~ Version {target_ip} GRE (Build XXXXXX) '''' By Martin Roesch & The Snort Team: http://www.snort.org/contact#team Copyright (C) 2014 Cisco and/or its affiliates. All rights reserved. Copyright (C) 1998-2013 Sourcefire, Inc., et al. Using libpcap version 1.9.1 (with TPACKET_V3) Using PCRE version: 8.39 2016-06-14 Using ZLIB version: 1.2.11

**Expected:** ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snort.conf -T Running in Test mode --== Initializing Snort ==-- Initializing Output Plugins! Initializing Preprocessors! Initializing Plug-ins! Parsing Rules file "/etc/snort/snort.conf" PortVar 'HTTP_PORTS' defined : [ 80:81 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:7145 7510 7777 7779 8000 8008 8014 8028 8080 8085 8088 8090 8118 8123 8180:8181 8243 8280 8300

### 3. First Interaction with Snort (command 2)

The First Interaction with Snort First, let's verify snort is installed. The following command will show you the instance version. Before getting your hands dirty, we should ensure our configuration file is valid. Here "-T" is used for testing configuration, and "-c" is identifying the configuration file (snort.conf). Note that it is possible to use an additional configuration file by pointing it with "-c". Once we use a configuration file, snort got much more power! The configuration file is an Documented artifact: configuration check user@ubuntu$ sudo snort -c /etc/snort/snort.conf -T --== Initializing Snort ==-- Initializing Output Plugins! Initializing Preprocessors! Initializing Plug-ins! ... [Output truncated] --== Initialization Complete ==-- ,,_ -*> Snort! <*- o" )~ Version {target_ip} GRE (Build XXXX) '''' By Martin Roesch & The Snort Team: http://www.snort.org/contact#team Copyright (C) 2014 Cisco and/or its affiliates. All rights reserved. Copyright (C) 1998-2013 Sourcefire,

**Expected:** ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snort.conf -T Running in Test mode --== Initializing Snort ==-- Initializing Output Plugins! Initializing Preprocessors! Initializing Plug-ins! Parsing Rules file "/etc/snort/snort.conf" PortVar 'HTTP_PORTS' defined : [ 80:81 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:7145 7510 7777 7779 8000 8008 8014 8028 8080 8085 8088 8090 8118 8123 8180:8181 8243 8280 8300

### 4. First Interaction with Snort (command 3)

The First Interaction with Snort First, let's verify snort is installed. The following command will show you the instance version. Before getting your hands dirty, we should ensure our configuration file is valid. Here "-T" is used for testing configuration, and "-c" is identifying the configuration file (snort.conf). Note that it is possible to use an additional configuration file by pointing it with "-c". Once we use a configuration file, snort got much more power! The configuration file is an Documented artifact: ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ snort -V ,,_ -*> Snort! <*- o" )~ Version {target_ip} GRE (Build 149) '''' By Martin Roesch & The Snort Team: http://www.snort.org/contact#team Copyright (C) 2014 Cisco and/or its affiliates. All rights reserved. Copyright (C) 1998-2013 Sourcefire, Inc., et al. Using libpcap version 1.9.1 (with TPACKET_V3) Using PCRE version: 8.39 2016-06-14 Using ZLIB version: 1.2.11

**Expected:** ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snort.conf -T Running in Test mode --== Initializing Snort ==-- Initializing Output Plugins! Initializing Preprocessors! Initializing Plug-ins! Parsing Rules file "/etc/snort/snort.conf" PortVar 'HTTP_PORTS' defined : [ 80:81 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:7145 7510 7777 7779 8000 8008 8014 8028 8080 8085 8088 8090 8118 8123 8180:8181 8243 8280 8300

### 5. Operation Mode 1: Sniffer Mode

Let's run Snort in Sniffer Mode Like tcpdump, Snort has various flags capable of viewing various data about the packet it is ingesting. Sniffer mode parameters are explained in the table below; Parameter Description v Verbose. Display the TCP/IP output in the console. d Display the packet data (payload). e Display the link-layer (TCP/IP/UDP/ICMP) headers. X Display the full packet details in HEX. i This parameter helps to define a specific network interface to listen/sniff. Once you have multipl Documented artifact: sniffing with -v user@ubuntu$ sudo snort -v Running in packet dump mode --== Initializing Snort ==-- ... Commencing packet processing (pid=64) 12/01-20:10:13.846653 {target_ip}:34316 -> {target_ip}:53 UDP TTL:64 TOS:0x0 ID:23826 IpLen:20 DgmLen:64 DF Len: 36 =+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+ 12/01-20:10:13.846794 {target_ip}:38655 -> {target_ip}:53 UDP TTL:64 TOS:0x0 ID:23827 IpLen:20 DgmLen:64 DF Len: 36 ============================

**Expected:** root@ip-10-10-81-86:/home/ubuntu# ls Desktop Documents Downloads Music Pictures Public Templates Videos root@ip-10-10-81-86:/home/ubuntu# cd Desktop/ root@ip-10-10-81-86:/home/ubuntu/Desktop# ls Task-Exercises root@ip-10-10-81-86:/home/ubuntu/Desktop# cd Task-Exercises/ root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls Config-Sample Exercise-Files traffic-generator.sh root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls -lah total 28K drwx------ 5 ubuntu ubuntu 4.0K Jan 10 2022 

### 6. Operation Mode 1: Sniffer Mode (command 2)

Let's run Snort in Sniffer Mode Like tcpdump, Snort has various flags capable of viewing various data about the packet it is ingesting. Sniffer mode parameters are explained in the table below; Parameter Description v Verbose. Display the TCP/IP output in the console. d Display the packet data (payload). e Display the link-layer (TCP/IP/UDP/ICMP) headers. X Display the full packet details in HEX. i This parameter helps to define a specific network interface to listen/sniff. Once you have multipl Documented artifact: sniffing with -d user@ubuntu$ sudo snort -d Running in packet dump mode --== Initializing Snort ==-- ... Commencing packet processing (pid=67) 12/01-20:45:42.068675 {target_ip}:37820 -> {target_ip}:53 UDP TTL:64 TOS:0x0 ID:53099 IpLen:20 DgmLen:56 DF Len: 28 99 A5 01 00 00 01 00 00 00 00 00 00 06 67 6F 6F .............goo 67 6C 65 03 63 6F 6D 00 00 1C 00 01 gle.com..... =+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+ WARNING: No preprocessors conf

**Expected:** root@ip-10-10-81-86:/home/ubuntu# ls Desktop Documents Downloads Music Pictures Public Templates Videos root@ip-10-10-81-86:/home/ubuntu# cd Desktop/ root@ip-10-10-81-86:/home/ubuntu/Desktop# ls Task-Exercises root@ip-10-10-81-86:/home/ubuntu/Desktop# cd Task-Exercises/ root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls Config-Sample Exercise-Files traffic-generator.sh root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls -lah total 28K drwx------ 5 ubuntu ubuntu 4.0K Jan 10 2022 

### 7. Operation Mode 1: Sniffer Mode (command 3)

Let's run Snort in Sniffer Mode Like tcpdump, Snort has various flags capable of viewing various data about the packet it is ingesting. Sniffer mode parameters are explained in the table below; Parameter Description v Verbose. Display the TCP/IP output in the console. d Display the packet data (payload). e Display the link-layer (TCP/IP/UDP/ICMP) headers. X Display the full packet details in HEX. i This parameter helps to define a specific network interface to listen/sniff. Once you have multipl Documented artifact: sniffing with -de user@ubuntu$ sudo snort -de Running in packet dump mode --== Initializing Snort ==-- ... Commencing packet processing (pid=70) 12/01-20:55:26.958773 00:0C:29:A5:B7:A2 -> 00:50:56:E1:9B:9D type:0x800 len:0x46 {target_ip}:47395 -> {target_ip}:53 UDP TTL:64 TOS:0x0 ID:64294 IpLen:20 DgmLen:56 DF Len: 28 6D 9C 01 00 00 01 00 00 00 00 00 00 06 67 6F 6F m............goo 67 6C 65 03 63 6F 6D 00 00 01 00 01 gle.com..... =+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+

**Expected:** root@ip-10-10-81-86:/home/ubuntu# ls Desktop Documents Downloads Music Pictures Public Templates Videos root@ip-10-10-81-86:/home/ubuntu# cd Desktop/ root@ip-10-10-81-86:/home/ubuntu/Desktop# ls Task-Exercises root@ip-10-10-81-86:/home/ubuntu/Desktop# cd Task-Exercises/ root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls Config-Sample Exercise-Files traffic-generator.sh root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls -lah total 28K drwx------ 5 ubuntu ubuntu 4.0K Jan 10 2022 

### 8. Operation Mode 2: Packet Logger Mode

Let's run Snort in Logger Mode You can use Snort as a sniffer and log the sniffed packets via logger mode. You only need to use the packet logger mode parameters, and Snort does the rest to accomplish this. Packet logger parameters are explained in the table below; Parameter Description l Logger mode, target log and alert output directory. Default output folder is /var/log/snort The default action is to dump as tcpdump format in /var/log/snort K ASCII Log packets in ASCII format. r Reading optio Documented artifact: logging with -l user@ubuntu$ sudo snort -dev -l . Running in packet logging mode --== Initializing Snort ==-- Initializing Output Plugins! Log directory = /var/log/snort pcap DAQ configured to passive. Acquiring network traffic from "ens33". Decoding Ethernet --== Initialization Complete ==-- ... Commencing packet processing (pid=2679) WARNING: No preprocessors configured for policy 0. WARNING: No preprocessors configured for policy 0.

**Expected:** output directory.

### 9. Operation Mode 2: Packet Logger Mode (command 2)

Let's run Snort in Logger Mode You can use Snort as a sniffer and log the sniffed packets via logger mode. You only need to use the packet logger mode parameters, and Snort does the rest to accomplish this. Packet logger parameters are explained in the table below; Parameter Description l Logger mode, target log and alert output directory. Default output folder is /var/log/snort The default action is to dump as tcpdump format in /var/log/snort K ASCII Log packets in ASCII format. r Reading optio Documented artifact: checking the log file user@ubuntu$ ls . snort.log.1638459842

**Expected:** output directory.

### 10. Operation Mode 2: Packet Logger Mode (command 3)

Let's run Snort in Logger Mode You can use Snort as a sniffer and log the sniffed packets via logger mode. You only need to use the packet logger mode parameters, and Snort does the rest to accomplish this. Packet logger parameters are explained in the table below; Parameter Description l Logger mode, target log and alert output directory. Default output folder is /var/log/snort The default action is to dump as tcpdump format in /var/log/snort K ASCII Log packets in ASCII format. r Reading optio Documented artifact: logging with -K ASCII user@ubuntu$ sudo snort -dev -K ASCII -l . Running in packet logging mode --== Initializing Snort ==-- Initializing Output Plugins! Log directory = /var/log/snort pcap DAQ configured to passive. Acquiring network traffic from "ens33". Decoding Ethernet --== Initialization Complete ==-- ... Commencing packet processing (pid=2679) WARNING: No preprocessors configured for policy 0. WARNING: No preprocessors configured for policy 0.

**Expected:** output directory.

### 11. Operation Mode 3: IDS/IPS

Snort in IDS/IPS Mode Capabilities of Snort are not limited to sniffing and logging the traffic. IDS/IPS mode helps you manage the traffic according to user-defined rules. Note that (N)IDS/IPS mode depends on the rules and configuration. TASK-10 summarises the essential paths, files and variables. Also, TASK-3 covers configuration testing. Here, we need to understand the operating logic first, and then we will be going into rules in TASK-9. Let's run Snort in IDS/IPS Mode NIDS mode parameters ar Documented artifact: running in background mode user@ubuntu$ sudo snort -c /etc/snort/snort.conf -D Spawning daemon child... My daemon child 2898 lives... Daemon parent exiting (0)

**Expected:** ubuntu@ip-10-10-52-242:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snort.conf -A full -l . Running in IDS mode --== Initializing Snort ==-- Initializing Output Plugins! Initializing Preprocessors! Initializing Plug-ins! Parsing Rules file "/etc/snort/snort.conf" PortVar 'HTTP_PORTS' defined : [ 80:81 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:7145 7510 7777 7779 8000 8008 8014 8028 8080 8085 8088 8090 8118 8123 8180:8181 8243 8

### 12. Operation Mode 3: IDS/IPS (command 2)

Snort in IDS/IPS Mode Capabilities of Snort are not limited to sniffing and logging the traffic. IDS/IPS mode helps you manage the traffic according to user-defined rules. Note that (N)IDS/IPS mode depends on the rules and configuration. TASK-10 summarises the essential paths, files and variables. Also, TASK-3 covers configuration testing. Here, we need to understand the operating logic first, and then we will be going into rules in TASK-9. Let's run Snort in IDS/IPS Mode NIDS mode parameters ar Documented artifact: running in background mode user@ubuntu$ ps -ef | grep snort root 2898 1706 0 05:53 ? 00:00:00 snort -c /etc/snort/snort.conf -D

**Expected:** ubuntu@ip-10-10-52-242:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snort.conf -A full -l . Running in IDS mode --== Initializing Snort ==-- Initializing Output Plugins! Initializing Preprocessors! Initializing Plug-ins! Parsing Rules file "/etc/snort/snort.conf" PortVar 'HTTP_PORTS' defined : [ 80:81 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:7145 7510 7777 7779 8000 8008 8014 8028 8080 8085 8088 8090 8118 8123 8180:8181 8243 8

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
