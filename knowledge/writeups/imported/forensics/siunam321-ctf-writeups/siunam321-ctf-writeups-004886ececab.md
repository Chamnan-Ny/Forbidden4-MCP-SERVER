# Trick or Breach

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB7C96DC1089FB7C`
> Repository: siunam321/CTF-Writeups
> Original path: HackTheBoo/Forensics/Trick-or-Breach/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Forensics/Trick-or-Breach/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Our company has been working on a secret project for almost a year. None knows about the subject, although rumor is that it is about an old Halloween legend where an old witch in the woods invented a potion to bring pumpkins to life, but in a more up-to-date approach. Unfortunately, we learned that malicious actors accessed our network in a massive cyber attack. Our security team found that the hack had occurred when a group of children came into the office's security external room for trick or treat. One of the children was found to be a paid actor and managed to insert a USB into one of the security personnel's computers, which allowed the hackers to gain access to the company's systems. W

## Concept

Our company has been working on a secret project for almost a year. None knows about the subject, although rumor is that it is about an old Halloween legend where an old witch in the woods invented a potion to bring pumpkins to life, but in a more up-to-date approach. Unfortunately, we learned that malicious actors accessed our network in a massive cyber attack. Our security team found that the hack had occurred when a group of children came into the office's security external room for trick or treat. One of the children was found to be a paid actor and managed to insert a USB into one of the security personnel's computers, which allowed the hackers to gain access to the company's systems. W

## Objective

Reproduce the documented solution for Trick or Breach and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Find the flag

## Tools

strings, file, wireshark, tshark

## Phases

### analysis: Background

Our company has been working on a secret project for almost a year. None knows about the subject, although rumor is that it is about an old Halloween legend where an old witch in the woods invented a potion to bring pumpkins to life, but in a more up-to-date approach. Unfortunately, we learned that malicious actors accessed our network in a massive cyber attack. Our security team found that the hack had occurred when a group of children came into the office's security external room for trick or

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach]
└─# unzip forensics_trick_or_breach.zip    
Archive:  forensics_trick_or_breach.zip
  inflating: capture.pcap

┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach]
└─# file capture.pcap    
capture.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Ethernet, capture length 262144)

### flag_recovery: Find the flag

Let's inspect that in WireShark! As you can see, there are lots of DNS queries! Let's click one of those queries, and follow UDP stream! Found domain: pumpkincorp.com Hmm... Why the subdomain is a weird random hexed string?? Well, this kind of weird actions are the indicators of DNS exfiltration activities. Now, we can extract all the subdomain via tshark (Command line version of WireShark): Hmm... Those hex strings look sussy, let's convert it to ASCII via xxd! xml?? Let's output it to a file:

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach]
└─# tshark -Y "dns.flags.response == 0" -T fields -e "dns.qry.name" -e "dns.qry.name" -r capture.pcap | cut -d '.' -f1 | tr -d '\n' | xxd -r -p > dns_subdomains
Running as user "root" and group "root". This could be dangerous.
                                                                                                           
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach]
└─# file dns_subdomains 
dns_subdomains: Microsoft Excel 2007+

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach]
└─# wireshark capture.pcap
...
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach]
└─# tshark -Y "dns.flags.response == 0" -T fields -e "dns.qry.name" -e "dns.qry.name" -r capture.pcap | cut -d '.' -f1
Running as user "root" and group "root". This could be dangerous.
	504b0304140008080800a52c47550000000000000000000000
	0018000000786c2f64726177696e67732f64726177696e6731
	2e786d6c9dd05d6ec2300c07f013ec0e55de695a181343145e
	d04e300ee0256e1b918fca0ea3dc7ed14a36697b011e6dcb3f
	f9efcd6e74b6f84462137c23eab212057a15b4f15d230eef6f
	b395283882d76083c7465c90c56efbb41935adcfbca722ed7b
	5ea7b2117d8cc35a4a563d3ae0320ce8d3b40de420a6923aa9
	09ce497656ceabea45f240089a7bc4b89f26e2eac1039a03e3
	[...]
...
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Trick-or-Breach]
└─# tshark -Y "dns.flags.response == 0" -T fields -e "dns.qry.name" -e "dns.qry.name" -r capture.pcap | cut -d '.' -f1 | tr -d '\n' | xxd -r -p
Running as user "root" and group "root". This could be dangerous.
�,GUxl/drawings/drawing1.xml��]n�0
                                  ��U�iZC^�N0�%n����~�J6i{m�?���nt��Db|#�z��]#�o��(8��`��F\��n��5�ϼ�"�{^��}��ZJV=:�2
� ��:�  �

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HackTheBoo/Forensics/Trick-or-Breach/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Forensics/Trick-or-Breach/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
