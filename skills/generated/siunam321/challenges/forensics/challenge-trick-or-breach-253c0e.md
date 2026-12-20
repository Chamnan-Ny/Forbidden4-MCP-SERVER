---
id: challenge-trick-or-breach-253c0e
name: Trick or Breach
description: Our company has been working on a secret project for almost a year. None knows about the subject, although rumor is that it is about an old Halloween legend where an old witch in the woods invented a potion to bring pumpkins to life, but in a more up-to-date approach. Unfortunately, we learned that malicious actors accessed our network in a massive cyber attack. Our security team found that the hack had occurred when a group of children came into the office's security external room for trick or treat. One of the children was found to be a paid actor and managed to insert a USB into one of the 
category: forensics
triggers: [trick or breach, network_forensics, unknown, trick, breach]
tools: [strings, file, wireshark, tshark]
artifacts: [.zip, .pcap]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-004886ececab
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Trick or Breach

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-004886ececab.json` (`TECH-DB7C96DC1089FB7C`)
**Source validation:** `imported`

## When to use

- Trick or Breach
- network_forensics
- Unknown

## Steps

### 1. Background

Our company has been working on a secret project for almost a year. None knows about the subject, although rumor is that it is about an old Halloween legend where an old witch in the woods invented a potion to bring pumpkins to life, but in a more up-to-date approach. Unfortunately, we learned that malicious actors accessed our network in a massive cyber attack. Our security team found that the hack had occurred when a group of children came into the office's security external room for trick or Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach] └─# unzip forensics_trick_or_breach.zip Archive: forensics_trick_or_breach.zip inflating: capture.pcap ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach] └─# file capture.pcap capture.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Ethernet, capture length 262144)

### 2. Find the flag

Let's inspect that in WireShark! As you can see, there are lots of DNS queries! Let's click one of those queries, and follow UDP stream! Found domain: pumpkincorp.com Hmm... Why the subdomain is a weird random hexed string?? Well, this kind of weird actions are the indicators of DNS exfiltration activities. Now, we can extract all the subdomain via tshark (Command line version of WireShark): Hmm... Those hex strings look sussy, let's convert it to ASCII via xxd! xml?? Let's output it to a file: Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach] └─# tshark -Y "dns.flags.response == 0" -T fields -e "dns.qry.name" -e "dns.qry.name" -r capture.pcap | cut -d '.' -f1 | tr -d '\n' | xxd -r -p > dns_subdomains Running as user "root" and group "root". This could be dangerous. ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach] └─# file dns_subdomains dns_subdomains: Microsoft Excel 2007+

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach] └─# wireshark capture.pcap ... ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach] └─# tshark -Y "dns.flags.response == 0" -T fields -e "dns.qry.name" -e "dns.qry.name" -r capture.pcap | cut -d '.' -f1 Running as user "root" and group "root". This could be dangerous. 504b0304140008080800a52c47550000000000000000000000 0018000000786c2f64726177696e67732f64726177696e6731 2e786d6c9dd05d6ec2300c07f013ec0e55de695a181343145e d04e300

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
