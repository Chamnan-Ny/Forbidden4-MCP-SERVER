# Pcap Inspection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F0E30EC98D682CD`
> Repository: shishirsub10/hacktricks
> Original path: forensics/basic-forensic-methodology/pcap-inspection/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/forensics/basic-forensic-methodology/pcap-inspection/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

If the header of your pcap is broken you should try to fix it using: http://f00l.de/hacking/pcapfix.php Extract information and search for malware inside a pcap in PacketTotal Search for malicious activity using www.virustotal.com and www.hybrid-analysis.com

## Concept

Check if you can find any fingerprint of a known malware: {% content-ref url="../malware-analysis.md" %} malware-analysis.md {% endcontent-ref %}

## Objective

Reproduce the documented solution for Pcap Inspection and recover the flag.

## Prerequisites

- Install: sudo apt-get install xplico; apt-get install suricata; apt-get install oinkmaster

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Xplico Framework
- Xplico Framework (command 2)
- Ngrep
- Suricata

## Tools

file, wireshark, hashcat

## Phases

### analysis: Xplico Framework

Xplico _(only linux)_ can analyze a pcap and extract information from it. For example, from a pcap file Xplico, extracts each email (POP, IMAP, and SMTP protocols), all HTTP contents, each VoIP call (SIP), FTP, TFTP, and so on. Install Run Access to _127.0.0.1:9876_ with credentials _xplico:xplico_ Then create a new case, create a new session inside the case and upload the pcap file.

```bash
sudo bash -c 'echo "deb http://repo.xplico.org/ $(lsb_release -s -c) main" /etc/apt/sources.list'
sudo apt-key adv --keyserver keyserver.ubuntu.com --recv-keys 791C25CE
sudo apt-get update
sudo apt-get install xplico
```

### analysis: Xplico Framework (command 2)

Xplico _(only linux)_ can analyze a pcap and extract information from it. For example, from a pcap file Xplico, extracts each email (POP, IMAP, and SMTP protocols), all HTTP contents, each VoIP call (SIP), FTP, TFTP, and so on. Install Run Access to _127.0.0.1:9876_ with credentials _xplico:xplico_ Then create a new case, create a new session inside the case and upload the pcap file.

```bash
/etc/init.d/apache2 restart
/etc/init.d/xplico start
```

### analysis: Ngrep

If you are looking for something inside the pcap you can use ngrep. Here is an example using the main filters:

```bash
ngrep -I packets.pcap "^GET" "port 80 and tcp and host 192.168 and dst host 192.168 and src host 192.168"
```

### analysis: Suricata

Install and setup Check pcap

Documented artifact:
apt-get install suricata
apt-get install oinkmaster
echo "url = http://rules.emergingthreats.net/open/suricata/emerging.rules.tar.gz" >> /etc/oinkmaster.conf
oinkmaster -C /etc/oinkmaster.conf -o /etc/suricata/rules

**Expected:** suricata -r packets.pcap -c /etc/suricata/suricata.yaml -k none -v -l log

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `forensics/basic-forensic-methodology/pcap-inspection/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/forensics/basic-forensic-methodology/pcap-inspection/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
