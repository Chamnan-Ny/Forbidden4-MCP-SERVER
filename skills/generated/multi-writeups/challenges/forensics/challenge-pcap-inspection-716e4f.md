---
id: challenge-pcap-inspection-716e4f
name: Pcap Inspection
description: If the header of your pcap is broken you should try to fix it using: http://f00l.de/hacking/pcapfix.php Extract information and search for malware inside a pcap in PacketTotal Search for malicious activity using www.virustotal.com and www.hybrid-analysis.com
category: forensics
triggers: [pcap inspection, network_forensics, unknown, pcap, inspection]
tools: [file, wireshark, hashcat]
artifacts: [.gz, .conf, .pcap]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-214656a18029
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Pcap Inspection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-214656a18029.json` (`TECH-5F0E30EC98D682CD`)
**Source validation:** `imported`

## When to use

- Pcap Inspection
- network_forensics
- Unknown

## Steps

### 1. Xplico Framework

Xplico _(only linux)_ can analyze a pcap and extract information from it. For example, from a pcap file Xplico, extracts each email (POP, IMAP, and SMTP protocols), all HTTP contents, each VoIP call (SIP), FTP, TFTP, and so on. Install Run Access to _127.0.0.1:9876_ with credentials _xplico:xplico_ Then create a new case, create a new session inside the case and upload the pcap file.

```bash
sudo bash -c 'echo "deb http://repo.xplico.org/ $(lsb_release -s -c) main" /etc/apt/sources.list'
sudo apt-key adv --keyserver keyserver.ubuntu.com --recv-keys 791C25CE
sudo apt-get update
sudo apt-get install xplico
```

### 2. Xplico Framework (command 2)

Xplico _(only linux)_ can analyze a pcap and extract information from it. For example, from a pcap file Xplico, extracts each email (POP, IMAP, and SMTP protocols), all HTTP contents, each VoIP call (SIP), FTP, TFTP, and so on. Install Run Access to _127.0.0.1:9876_ with credentials _xplico:xplico_ Then create a new case, create a new session inside the case and upload the pcap file.

```bash
/etc/init.d/apache2 restart
/etc/init.d/xplico start
```

### 3. Ngrep

If you are looking for something inside the pcap you can use ngrep. Here is an example using the main filters:

```bash
ngrep -I packets.pcap "^GET" "port 80 and tcp and host 192.168 and dst host 192.168 and src host 192.168"
```

### 4. Suricata

Install and setup Check pcap Documented artifact: apt-get install suricata apt-get install oinkmaster echo "url = http://rules.emergingthreats.net/open/suricata/emerging.rules.tar.gz" >> /etc/oinkmaster.conf oinkmaster -C /etc/oinkmaster.conf -o /etc/suricata/rules

**Expected:** suricata -r packets.pcap -c /etc/suricata/suricata.yaml -k none -v -l log

## Placeholders to review

`GET`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
