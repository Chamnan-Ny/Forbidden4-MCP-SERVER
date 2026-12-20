# site specific rules

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EC8FBBC0117BD3D3`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Snort.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Snort.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

This room expects you to be familiar with basic Linux command-line functionalities like general system navigation and Network fundamentals (ports, protocols and traffic data). The room aims to encourage you to start working with Snort to analyse live and captured traffic. Before joining this room, we suggest completing the 'Network Fundamentals' module. If you have general knowledge of network basics and Linux fundamentals, you will be ready to begin! If you feel you need assistance in the Linux command line, you can always refer to our "Linux Fundamentals" rooms (here 1 2 3); SNORT is an open-source, rule-based Network Intrusion Detection and Prevention System (NIDS/NIPS). It was developed

## Concept

This room expects you to be familiar with basic Linux command-line functionalities like general system navigation and Network fundamentals (ports, protocols and traffic data). The room aims to encourage you to start working with Snort to analyse live and captured traffic. Before joining this room, we suggest completing the 'Network Fundamentals' module. If you have general knowledge of network basics and Linux fundamentals, you will be ready to begin! If you feel you need assistance in the Linux command line, you can always refer to our "Linux Fundamentals" rooms (here 1 2 3); SNORT is an open-source, rule-based Network Intrusion Detection and Prevention System (NIDS/NIPS). It was developed

## Objective

Reproduce the documented solution for site specific rules and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Interactive Material and VM
- First Interaction with Snort
- First Interaction with Snort (command 2)
- First Interaction with Snort (command 3)

## Tools

netcat, file, foremost, wireshark, tcpdump, john

## Phases

### analysis: Interactive Material and VM

Once the machine had fully started, you will see a folder named "Task-Exercises" on the Desktop. Each exercise has an individual folder and files; use them accordingly to the questions. Everything you need is located under the "Task-Exercises" folder. There are two sub-folders available; Config-Sample - Sample configuration and rule files. These files are provided to show what the configuration files look like. Installed Snort instance doesn't use them, so feel free to practice and modify them.

Documented artifact:
executing the traffic generator script

           
user@ubuntu$ sudo ./traffic-generator.sh

**Expected:** wx------ 2 ubuntu ubuntu 4.0K Jan  6  2022 Config-Sample
drwx------ 7 ubuntu ubuntu 4.0K Feb  4  2022 Exercise-Files
-rwxrwxr-x 1 ubuntu ubuntu 1.7K Jan 10  2022 traffic-generator.sh
ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ ./.
./                         .easy.sh
../                        .traffic-generator-source/
ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ ./.easy.sh 
Too Easy!

### analysis: First Interaction with Snort

The First Interaction with Snort First, let's verify snort is installed. The following command will show you the instance version. Before getting your hands dirty, we should ensure our configuration file is valid. Here "-T" is used for testing configuration, and "-c" is identifying the configuration file (snort.conf). Note that it is possible to use an additional configuration file by pointing it with "-c". Once we use a configuration file, snort got much more power! The configuration file is an

Documented artifact:
version check

           
user@ubuntu$ snort -V

   ,,_     -*> Snort! <*-
  o"  )~   Version {target_ip} GRE (Build XXXXXX) 
   ''''    By Martin Roesch & The Snort Team: http://www.snort.org/contact#team
           Copyright (C) 2014 Cisco and/or its affiliates. All rights reserved.
           Copyright (C) 1998-2013 Sourcefire, Inc., et al.
           Using libpcap version 1.9.1 (with TPACKET_V3)
           Using PCRE version: 8.39 2016-06-14
           Using ZLIB version: 1.2.11

**Expected:** ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snort.conf -T
Running in Test mode

        --== Initializing Snort ==--
Initializing Output Plugins!
Initializing Preprocessors!
Initializing Plug-ins!
Parsing Rules file "/etc/snort/snort.conf"
PortVar 'HTTP_PORTS' defined :  [ 80:81 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:7145 7510 7777 7779 8000 8008 8014 8028 8080 8085 8088 8090 8118 8123 8180:8181 8243 8280 8300 8800 8888 8899 9000 9060 9080 9090:9091 9443 9999 11371 34443:34444 41080 50002 55555 ]
PortVar 'SHELLCODE_PORTS' defined :  [ 0:79 81:65535 ]
PortVar 'ORACLE_PORTS' defined :  [ 1024:65535 ]
PortVar 'SSH_PORTS' defined :  [ 22 ]
PortVar 'FTP_PORTS' defined :  [ 21 2100 3535 ]
PortVar 'SIP_PORTS' defined :  [ 5060:5061 5600 ]
PortVar 'FILE_DATA_PORTS' defined :  [ 80:81 110 143 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:714
...
ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snortv2.conf -T
Running in Test mode

        --== Initializing Snort ==--
Initializing Output Plugins!
Initializing Pre

### analysis: First Interaction with Snort (command 2)

The First Interaction with Snort First, let's verify snort is installed. The following command will show you the instance version. Before getting your hands dirty, we should ensure our configuration file is valid. Here "-T" is used for testing configuration, and "-c" is identifying the configuration file (snort.conf). Note that it is possible to use an additional configuration file by pointing it with "-c". Once we use a configuration file, snort got much more power! The configuration file is an

Documented artifact:
configuration check

           
user@ubuntu$ sudo snort -c /etc/snort/snort.conf -T 

        --== Initializing Snort ==--
Initializing Output Plugins!
Initializing Preprocessors!
Initializing Plug-ins!
... [Output truncated]
        --== Initialization Complete ==--

   ,,_     -*> Snort! <*-
  o"  )~   Version {target_ip} GRE (Build XXXX) 
   ''''    By Martin Roesch & The Snort Team: http://www.snort.org/contact#team
           Copyright (C) 2014 Cisco and/or its affiliates. All rights reserved.
           Copyright (C) 1998-2013 Sourcefire, Inc., et al.
           Using libpcap version 1.9.1 (with TPACKET_V3)
           Using PCRE version: 8.39 2016-06-14
           Using ZLIB version: 1.2.11

           Rules Engine: SF_SNORT_DETECTION_ENGINE  Version 2.4  
           Preprocessor Object: SF_GTP  Version 1.1  
           Preprocessor Object: SF_SIP  Version 1.1  
           Preprocessor Object: SF_SSH  Version 1.1  
           Preprocessor Object: SF_SMTP

**Expected:** ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snort.conf -T
Running in Test mode

        --== Initializing Snort ==--
Initializing Output Plugins!
Initializing Preprocessors!
Initializing Plug-ins!
Parsing Rules file "/etc/snort/snort.conf"
PortVar 'HTTP_PORTS' defined :  [ 80:81 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:7145 7510 7777 7779 8000 8008 8014 8028 8080 8085 8088 8090 8118 8123 8180:8181 8243 8280 8300 8800 8888 8899 9000 9060 9080 9090:9091 9443 9999 11371 34443:34444 41080 50002 55555 ]
PortVar 'SHELLCODE_PORTS' defined :  [ 0:79 81:65535 ]
PortVar 'ORACLE_PORTS' defined :  [ 1024:65535 ]
PortVar 'SSH_PORTS' defined :  [ 22 ]
PortVar 'FTP_PORTS' defined :  [ 21 2100 3535 ]
PortVar 'SIP_PORTS' defined :  [ 5060:5061 5600 ]
PortVar 'FILE_DATA_PORTS' defined :  [ 80:81 110 143 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:714
...
ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snortv2.conf -T
Running in Test mode

        --== Initializing Snort ==--
Initializing Output Plugins!
Initializing Pre

### analysis: First Interaction with Snort (command 3)

The First Interaction with Snort First, let's verify snort is installed. The following command will show you the instance version. Before getting your hands dirty, we should ensure our configuration file is valid. Here "-T" is used for testing configuration, and "-c" is identifying the configuration file (snort.conf). Note that it is possible to use an additional configuration file by pointing it with "-c". Once we use a configuration file, snort got much more power! The configuration file is an

Documented artifact:
ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ snort -V

   ,,_     -*> Snort! <*-
  o"  )~   Version {target_ip} GRE (Build 149) 
   ''''    By Martin Roesch & The Snort Team: http://www.snort.org/contact#team
           Copyright (C) 2014 Cisco and/or its affiliates. All rights reserved.
           Copyright (C) 1998-2013 Sourcefire, Inc., et al.
           Using libpcap version 1.9.1 (with TPACKET_V3)
           Using PCRE version: 8.39 2016-06-14
           Using ZLIB version: 1.2.11

**Expected:** ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snort.conf -T
Running in Test mode

        --== Initializing Snort ==--
Initializing Output Plugins!
Initializing Preprocessors!
Initializing Plug-ins!
Parsing Rules file "/etc/snort/snort.conf"
PortVar 'HTTP_PORTS' defined :  [ 80:81 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:7145 7510 7777 7779 8000 8008 8014 8028 8080 8085 8088 8090 8118 8123 8180:8181 8243 8280 8300 8800 8888 8899 9000 9060 9080 9090:9091 9443 9999 11371 34443:34444 41080 50002 55555 ]
PortVar 'SHELLCODE_PORTS' defined :  [ 0:79 81:65535 ]
PortVar 'ORACLE_PORTS' defined :  [ 1024:65535 ]
PortVar 'SSH_PORTS' defined :  [ 22 ]
PortVar 'FTP_PORTS' defined :  [ 21 2100 3535 ]
PortVar 'SIP_PORTS' defined :  [ 5060:5061 5600 ]
PortVar 'FILE_DATA_PORTS' defined :  [ 80:81 110 143 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:714
...
ubuntu@ip-10-10-228-159:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snortv2.conf -T
Running in Test mode

        --== Initializing Snort ==--
Initializing Output Plugins!
Initializing Pre

### analysis: Operation Mode 1: Sniffer Mode

Let's run Snort in Sniffer Mode Like tcpdump, Snort has various flags capable of viewing various data about the packet it is ingesting. Sniffer mode parameters are explained in the table below; Parameter Description v Verbose. Display the TCP/IP output in the console. d Display the packet data (payload). e Display the link-layer (TCP/IP/UDP/ICMP) headers. X Display the full packet details in HEX. i This parameter helps to define a specific network interface to listen/sniff. Once you have multipl

Documented artifact:
sniffing with -v

           
user@ubuntu$ sudo snort -v
                             
Running in packet dump mode

        --== Initializing Snort ==--
...
Commencing packet processing (pid=64)
12/01-20:10:13.846653 {target_ip}:34316 -> {target_ip}:53
UDP TTL:64 TOS:0x0 ID:23826 IpLen:20 DgmLen:64 DF
Len: 36
=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+

12/01-20:10:13.846794 {target_ip}:38655 -> {target_ip}:53
UDP TTL:64 TOS:0x0 ID:23827 IpLen:20 DgmLen:64 DF
Len: 36
===============================================================================
Snort exiting

**Expected:** root@ip-10-10-81-86:/home/ubuntu# ls
Desktop  Documents  Downloads  Music  Pictures  Public  Templates  Videos
root@ip-10-10-81-86:/home/ubuntu# cd Desktop/
root@ip-10-10-81-86:/home/ubuntu/Desktop# ls
Task-Exercises
root@ip-10-10-81-86:/home/ubuntu/Desktop# cd Task-Exercises/
root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls
Config-Sample  Exercise-Files  traffic-generator.sh
root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls -lah
total 28K
drwx------ 5 ubuntu ubuntu 4.0K Jan 10  2022 .
drwxr-xr-x 3 ubuntu ubuntu 4.0K Jan 10  2022 ..
-rwxrwxr-x 1 ubuntu ubuntu   30 Dec 25  2021 .easy.sh
drwx------ 2 ubuntu ubuntu 4.0K Jan  6  2022 .traffic-generator-source
drwx------ 2 ubuntu ubuntu 4.0K Jan  6  2022 Config-Sample
drwx------ 7 ubuntu ubuntu 4.0K Feb  4  2022 Exercise-Files
-rwxrwxr-x 1 ubuntu ubuntu 1.7K Jan 10  2022 traffic-generator.sh
root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# sudo snort -v -i eth0
Running in packet dump mode

        --== Initializ

### analysis: Operation Mode 1: Sniffer Mode (command 2)

Let's run Snort in Sniffer Mode Like tcpdump, Snort has various flags capable of viewing various data about the packet it is ingesting. Sniffer mode parameters are explained in the table below; Parameter Description v Verbose. Display the TCP/IP output in the console. d Display the packet data (payload). e Display the link-layer (TCP/IP/UDP/ICMP) headers. X Display the full packet details in HEX. i This parameter helps to define a specific network interface to listen/sniff. Once you have multipl

Documented artifact:
sniffing with -d

           
user@ubuntu$ sudo snort -d
                             
Running in packet dump mode

        --== Initializing Snort ==--
...
Commencing packet processing (pid=67)

12/01-20:45:42.068675 {target_ip}:37820 -> {target_ip}:53
UDP TTL:64 TOS:0x0 ID:53099 IpLen:20 DgmLen:56 DF
Len: 28
99 A5 01 00 00 01 00 00 00 00 00 00 06 67 6F 6F  .............goo
67 6C 65 03 63 6F 6D 00 00 1C 00 01              gle.com.....

=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+

WARNING: No preprocessors configured for policy 0.
12/01-20:45:42.070742 {target_ip}:53 -> {target_ip}:44947
UDP TTL:128 TOS:0x0 ID:63307 IpLen:20 DgmLen:72
Len: 44
FE 64 81 80 00 01 00 01 00 00 00 00 06 67 6F 6F  .d...........goo
67 6C 65 03 63 6F 6D 00 00 01 00 01 C0 0C 00 01  gle.com.........
00 01 00 00 00 05 00 04 D8 3A CE CE              .........:..

=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+

**Expected:** root@ip-10-10-81-86:/home/ubuntu# ls
Desktop  Documents  Downloads  Music  Pictures  Public  Templates  Videos
root@ip-10-10-81-86:/home/ubuntu# cd Desktop/
root@ip-10-10-81-86:/home/ubuntu/Desktop# ls
Task-Exercises
root@ip-10-10-81-86:/home/ubuntu/Desktop# cd Task-Exercises/
root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls
Config-Sample  Exercise-Files  traffic-generator.sh
root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls -lah
total 28K
drwx------ 5 ubuntu ubuntu 4.0K Jan 10  2022 .
drwxr-xr-x 3 ubuntu ubuntu 4.0K Jan 10  2022 ..
-rwxrwxr-x 1 ubuntu ubuntu   30 Dec 25  2021 .easy.sh
drwx------ 2 ubuntu ubuntu 4.0K Jan  6  2022 .traffic-generator-source
drwx------ 2 ubuntu ubuntu 4.0K Jan  6  2022 Config-Sample
drwx------ 7 ubuntu ubuntu 4.0K Feb  4  2022 Exercise-Files
-rwxrwxr-x 1 ubuntu ubuntu 1.7K Jan 10  2022 traffic-generator.sh
root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# sudo snort -v -i eth0
Running in packet dump mode

        --== Initializ

### analysis: Operation Mode 1: Sniffer Mode (command 3)

Let's run Snort in Sniffer Mode Like tcpdump, Snort has various flags capable of viewing various data about the packet it is ingesting. Sniffer mode parameters are explained in the table below; Parameter Description v Verbose. Display the TCP/IP output in the console. d Display the packet data (payload). e Display the link-layer (TCP/IP/UDP/ICMP) headers. X Display the full packet details in HEX. i This parameter helps to define a specific network interface to listen/sniff. Once you have multipl

Documented artifact:
sniffing with -de

           
user@ubuntu$ sudo snort -de
                             
Running in packet dump mode

        --== Initializing Snort ==--
...
Commencing packet processing (pid=70)
12/01-20:55:26.958773 00:0C:29:A5:B7:A2 -> 00:50:56:E1:9B:9D type:0x800 len:0x46
{target_ip}:47395 -> {target_ip}:53 UDP TTL:64 TOS:0x0 ID:64294 IpLen:20 DgmLen:56 DF
Len: 28
6D 9C 01 00 00 01 00 00 00 00 00 00 06 67 6F 6F  m............goo
67 6C 65 03 63 6F 6D 00 00 01 00 01              gle.com.....

=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+

WARNING: No preprocessors configured for policy 0.
12/01-20:55:26.965226 00:50:56:E1:9B:9D -> 00:0C:29:A5:B7:A2 type:0x800 len:0x56
{target_ip}:53 -> {target_ip}:47395 UDP TTL:128 TOS:0x0 ID:63346 IpLen:20 DgmLen:72
Len: 44
6D 9C 81 80 00 01 00 01 00 00 00 00 06 67 6F 6F  m............goo
67 6C 65 03 63 6F 6D 00 00 01 00 01 C0 0C 00 01  gle.com.........
00 01 00 00 00 05 00 04 D8 3A D6 8E

**Expected:** root@ip-10-10-81-86:/home/ubuntu# ls
Desktop  Documents  Downloads  Music  Pictures  Public  Templates  Videos
root@ip-10-10-81-86:/home/ubuntu# cd Desktop/
root@ip-10-10-81-86:/home/ubuntu/Desktop# ls
Task-Exercises
root@ip-10-10-81-86:/home/ubuntu/Desktop# cd Task-Exercises/
root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls
Config-Sample  Exercise-Files  traffic-generator.sh
root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# ls -lah
total 28K
drwx------ 5 ubuntu ubuntu 4.0K Jan 10  2022 .
drwxr-xr-x 3 ubuntu ubuntu 4.0K Jan 10  2022 ..
-rwxrwxr-x 1 ubuntu ubuntu   30 Dec 25  2021 .easy.sh
drwx------ 2 ubuntu ubuntu 4.0K Jan  6  2022 .traffic-generator-source
drwx------ 2 ubuntu ubuntu 4.0K Jan  6  2022 Config-Sample
drwx------ 7 ubuntu ubuntu 4.0K Feb  4  2022 Exercise-Files
-rwxrwxr-x 1 ubuntu ubuntu 1.7K Jan 10  2022 traffic-generator.sh
root@ip-10-10-81-86:/home/ubuntu/Desktop/Task-Exercises# sudo snort -v -i eth0
Running in packet dump mode

        --== Initializ

### analysis: Operation Mode 2: Packet Logger Mode

Let's run Snort in Logger Mode You can use Snort as a sniffer and log the sniffed packets via logger mode. You only need to use the packet logger mode parameters, and Snort does the rest to accomplish this. Packet logger parameters are explained in the table below; Parameter Description l Logger mode, target log and alert output directory. Default output folder is /var/log/snort The default action is to dump as tcpdump format in /var/log/snort K ASCII Log packets in ASCII format. r Reading optio

Documented artifact:
logging with -l

           
user@ubuntu$ sudo snort -dev -l .
                             
Running in packet logging mode

        --== Initializing Snort ==--
Initializing Output Plugins!
Log directory = /var/log/snort
pcap DAQ configured to passive.
Acquiring network traffic from "ens33".
Decoding Ethernet

        --== Initialization Complete ==--
...
Commencing packet processing (pid=2679)
WARNING: No preprocessors configured for policy 0.
WARNING: No preprocessors configured for policy 0.

**Expected:** output directory.

### analysis: Operation Mode 2: Packet Logger Mode (command 2)

Let's run Snort in Logger Mode You can use Snort as a sniffer and log the sniffed packets via logger mode. You only need to use the packet logger mode parameters, and Snort does the rest to accomplish this. Packet logger parameters are explained in the table below; Parameter Description l Logger mode, target log and alert output directory. Default output folder is /var/log/snort The default action is to dump as tcpdump format in /var/log/snort K ASCII Log packets in ASCII format. r Reading optio

Documented artifact:
checking the log file

           
user@ubuntu$ ls .
                             
snort.log.1638459842

**Expected:** output directory.

### analysis: Operation Mode 2: Packet Logger Mode (command 3)

Let's run Snort in Logger Mode You can use Snort as a sniffer and log the sniffed packets via logger mode. You only need to use the packet logger mode parameters, and Snort does the rest to accomplish this. Packet logger parameters are explained in the table below; Parameter Description l Logger mode, target log and alert output directory. Default output folder is /var/log/snort The default action is to dump as tcpdump format in /var/log/snort K ASCII Log packets in ASCII format. r Reading optio

Documented artifact:
logging with -K ASCII

           
user@ubuntu$ sudo snort -dev -K ASCII -l .
                             
Running in packet logging mode

        --== Initializing Snort ==--
Initializing Output Plugins!
Log directory = /var/log/snort
pcap DAQ configured to passive.
Acquiring network traffic from "ens33".
Decoding Ethernet

        --== Initialization Complete ==--
...
Commencing packet processing (pid=2679)
WARNING: No preprocessors configured for policy 0.
WARNING: No preprocessors configured for policy 0.

**Expected:** output directory.

### analysis: Operation Mode 3: IDS/IPS

Snort in IDS/IPS Mode Capabilities of Snort are not limited to sniffing and logging the traffic. IDS/IPS mode helps you manage the traffic according to user-defined rules. Note that (N)IDS/IPS mode depends on the rules and configuration. TASK-10 summarises the essential paths, files and variables. Also, TASK-3 covers configuration testing. Here, we need to understand the operating logic first, and then we will be going into rules in TASK-9. Let's run Snort in IDS/IPS Mode NIDS mode parameters ar

Documented artifact:
running in background mode

           
user@ubuntu$ sudo snort -c /etc/snort/snort.conf -D

Spawning daemon child...
My daemon child 2898 lives...
Daemon parent exiting (0)

**Expected:** ubuntu@ip-10-10-52-242:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snort.conf -A full -l .
Running in IDS mode

        --== Initializing Snort ==--
Initializing Output Plugins!
Initializing Preprocessors!
Initializing Plug-ins!
Parsing Rules file "/etc/snort/snort.conf"
PortVar 'HTTP_PORTS' defined :  [ 80:81 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:7145 7510 7777 7779 8000 8008 8014 8028 8080 8085 8088 8090 8118 8123 8180:8181 8243 8280 8300 8800 8888 8899 9000 9060 9080 9090:9091 9443 9999 11371 34443:34444 41080 50002 55555 ]
PortVar 'SHELLCODE_PORTS' defined :  [ 0:79 81:65535 ]
PortVar 'ORACLE_PORTS' defined :  [ 1024:65535 ]
PortVar 'SSH_PORTS' defined :  [ 22 ]
PortVar 'FTP_PORTS' defined :  [ 21 2100 3535 ]
PortVar 'SIP_PORTS' defined :  [ 5060:5061 5600 ]
PortVar 'FILE_DATA_PORTS' defined :  [ 80:81 110 143 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 
...
practicing

root@ip-10-10-52-242:/home/ubuntu/Desktop/Task-Exercises# cd /etc/snort
root@ip-10-10-52-242:/etc/snort# ls
classification.config  gen-msg.map       rules       snort.debian.conf  thr

### analysis: Operation Mode 3: IDS/IPS (command 2)

Snort in IDS/IPS Mode Capabilities of Snort are not limited to sniffing and logging the traffic. IDS/IPS mode helps you manage the traffic according to user-defined rules. Note that (N)IDS/IPS mode depends on the rules and configuration. TASK-10 summarises the essential paths, files and variables. Also, TASK-3 covers configuration testing. Here, we need to understand the operating logic first, and then we will be going into rules in TASK-9. Let's run Snort in IDS/IPS Mode NIDS mode parameters ar

Documented artifact:
running in background mode

           
user@ubuntu$ ps -ef | grep snort

root        2898    1706  0 05:53 ?        00:00:00 snort -c /etc/snort/snort.conf -D

**Expected:** ubuntu@ip-10-10-52-242:~/Desktop/Task-Exercises$ sudo snort -c /etc/snort/snort.conf -A full -l .
Running in IDS mode

        --== Initializing Snort ==--
Initializing Output Plugins!
Initializing Preprocessors!
Initializing Plug-ins!
Parsing Rules file "/etc/snort/snort.conf"
PortVar 'HTTP_PORTS' defined :  [ 80:81 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 7144:7145 7510 7777 7779 8000 8008 8014 8028 8080 8085 8088 8090 8118 8123 8180:8181 8243 8280 8300 8800 8888 8899 9000 9060 9080 9090:9091 9443 9999 11371 34443:34444 41080 50002 55555 ]
PortVar 'SHELLCODE_PORTS' defined :  [ 0:79 81:65535 ]
PortVar 'ORACLE_PORTS' defined :  [ 1024:65535 ]
PortVar 'SSH_PORTS' defined :  [ 22 ]
PortVar 'FTP_PORTS' defined :  [ 21 2100 3535 ]
PortVar 'SIP_PORTS' defined :  [ 5060:5061 5600 ]
PortVar 'FILE_DATA_PORTS' defined :  [ 80:81 110 143 311 383 591 593 901 1220 1414 1741 1830 2301 2381 2809 3037 3128 3702 4343 4848 5250 6988 7000:7001 
...
practicing

root@ip-10-10-52-242:/home/ubuntu/Desktop/Task-Exercises# cd /etc/snort
root@ip-10-10-52-242:/etc/snort# ls
classification.config  gen-msg.map       rules       snort.debian.conf  thr

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Snort.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Snort.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
