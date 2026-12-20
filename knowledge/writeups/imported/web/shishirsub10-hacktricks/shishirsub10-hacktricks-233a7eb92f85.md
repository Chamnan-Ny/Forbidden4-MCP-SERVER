# 161,162,10161,10162/udp - Pentesting SNMP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A0B6E21A93F7F57B`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-snmp/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-snmp/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

SNMP - Simple Network Management Protocol is a protocol used to monitor different devices in the network (like routers, switches, printers, IoTs...). {% hint style="info" %} SNMP also uses the port 162/UDP for traps. These are data packets sent from the SNMP server to the client without being explicitly requested. {% endhint %}

## Concept

SNMP - Simple Network Management Protocol is a protocol used to monitor different devices in the network (like routers, switches, printers, IoTs...). {% hint style="info" %} SNMP also uses the port 162/UDP for traps. These are data packets sent from the SNMP server to the client without being explicitly requested. {% endhint %}

## Objective

Reproduce the documented solution for 161,162,10161,10162/udp - Pentesting SNMP and recover the flag.

## Prerequisites

- Install: apt-get install snmp-mibs-downloader

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Enumerating SNMP
- Enumerating SNMP (command 2)
- Enumerating SNMP (command 3)

## Tools

nmap, strings, file, hydra

## Phases

### analysis: Basic Information

SNMP - Simple Network Management Protocol is a protocol used to monitor different devices in the network (like routers, switches, printers, IoTs...). {% hint style="info" %} SNMP also uses the port 162/UDP for traps. These are data packets sent from the SNMP server to the client without being explicitly requested. {% endhint %}

**Expected:** PORT    STATE SERVICE REASON                 VERSION
161/udp open  snmp    udp-response ttl 244   ciscoSystems SNMPv3 server (public)

### enumeration: Enumerating SNMP

It is recommanded to install the following to see whats does mean each OID gathered from the device: If you know a valid community string, you can access the data using SNMPWalk or SNMP-Check: Thanks to extended queries (download-mibs), it is possible to enumerate even more about the system with the following command : SNMP has a lot of information about the host and things that you may find interesting are: Network interfaces (IPv4 and IPv6 address), Usernames, Uptime, Server/OS version, and pr

```bash
apt-get install snmp-mibs-downloader
download-mibs
# Finally comment the line saying "mibs :" in /etc/snmp/snmp.conf
sudo vi /etc/snmp/snmp.conf
```

### enumeration: Enumerating SNMP (command 2)

It is recommanded to install the following to see whats does mean each OID gathered from the device: If you know a valid community string, you can access the data using SNMPWalk or SNMP-Check: Thanks to extended queries (download-mibs), it is possible to enumerate even more about the system with the following command : SNMP has a lot of information about the host and things that you may find interesting are: Network interfaces (IPv4 and IPv6 address), Usernames, Uptime, Server/OS version, and pr

```bash
snmpbulkwalk -c [COMM_STRING] -v [VERSION] [IP] . #Don't forget the final dot
snmpbulkwalk -c public -v2c {target_ip} .

snmpwalk -v [VERSION_SNMP] -c [COMM_STRING] [DIR_IP]
snmpwalk -v [VERSION_SNMP] -c [COMM_STRING] [DIR_IP] {target_ip}.{target_ip}.1.3 #Get IPv6, needed dec2hex
snmpwalk -v [VERSION_SNMP] -c [COMM_STRING] [DIR_IP] NET-SNMP-EXTEND-MIB::nsExtendObjects #get extended
snmpwalk -v [VERSION_SNMP] -c [COMM_STRING] [DIR_IP] .1 #Enum all

snmp-check [DIR_IP] -p [PORT] -c [COMM_STRING]

nmap --script "snmp* and not snmp-brute" 

braa @:.1.3.6.* #Bruteforce specific OID
```

### enumeration: Enumerating SNMP (command 3)

It is recommanded to install the following to see whats does mean each OID gathered from the device: If you know a valid community string, you can access the data using SNMPWalk or SNMP-Check: Thanks to extended queries (download-mibs), it is possible to enumerate even more about the system with the following command : SNMP has a lot of information about the host and things that you may find interesting are: Network interfaces (IPv4 and IPv6 address), Usernames, Uptime, Server/OS version, and pr

```bash
snmpwalk -v X -c public  NET-SNMP-EXTEND-MIB::nsExtendOutputFull
```

### analysis: **Massive SNMP**

Braa is a mass SNMP scanner. The intended usage of such a tool is, of course, making SNMP queries – but unlike snmpwalk from net-snmp, it is able to query dozens or hundreds of hosts simultaneously, and in a single process. Thus, it consumes very few system resources and does the scanning VERY fast. Braa implements its OWN snmp stack, so it does NOT need any SNMP libraries like net-snmp. Syntax: braa \[Community-string]@\[IP of SNMP server]:\[iso id] This can extract a lot MB of information that

```bash
braa ignite123@{target_ip}:.1.3.6.*
```

### analysis: **Devices**

The process begins with the extraction of sysDesc MIB data ({target_ip}.{target_ip}.0) from each file to identify the devices. This is accomplished through the use of a grep command:

```bash
grep ".{target_ip}.{target_ip}.0" *.snmp
```

### analysis: **Identify Private String**

A crucial step involves identifying the private community string used by organizations, particularly on Cisco IOS routers. This string enables the extraction of running configurations from routers. The identification often relies on analyzing SNMP Trap data for the word "trap" with a grep command:

```bash
grep -i "trap" *.snmp
```

### analysis: **Usernames/Passwords**

Logs stored within MIB tables are examined for failed logon attempts, which might accidentally include passwords entered as usernames. Keywords such as _fail_, _failed_, or _login_ are searched to find valuable data:

```bash
grep -i "login\|fail" *.snmp
```

### analysis: **Emails**

Finally, to extract email addresses from the data, a grep command with a regular expression is used, focusing on patterns that match email formats:

```bash
grep -E -o "\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,6}\b" *.snmp
```

### analysis: HackTricks Automatic Commands

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks C

Documented artifact:
Protocol_Name: SNMP    #Protocol Abbreviation if there is one.
Port_Number:  161     #Comma separated if there is more than one.
Protocol_Description: Simple Network Managment Protocol         #Protocol Abbreviation Spelled out

Entry_1:
  Name: Notes
  Description: Notes for SNMP
  Note: |
    SNMP - Simple Network Management Protocol is a protocol used to monitor different devices in the network (like routers, switches, printers, IoTs...).

    https://book.hacktricks.xyz/pentesting/pentesting-snmp

Entry_2:
  Name: SNMP Check
  Description: Enumerate SNMP
  Command: snmp-check {IP}

Entry_3:
  Name: OneSixtyOne
  Description: Crack SNMP passwords
  Command: onesixtyone -c /usr/share/seclists/Discovery/SNMP/common-snmp-community-strings-onesixtyone.txt {IP} -w 100

Entry_4:
  Name: Nmap
  Description: Nmap snmp (no brute)
  Command: nmap --script "snmp* and not snmp-brute" {IP}

Entry_5:
  Name: Hydra Brute Force
  Description: Need Nothing
  Command: hydra -P

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-snmp/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-snmp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
