# IP fields? 406 - Malware Analysis Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5D998EFF5501A86`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Forensics/IP fields/readme.md
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Forensics/IP%20fields/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

My friend here is trying to send me the server's password but I'm failing to understand him. I think there's something weird about the ID field btw. Can you help?

## Concept

My friend here is trying to send me the server's password but I'm failing to understand him. I think there's something weird about the ID field btw. Can you help?

## Objective

Reproduce the documented solution for IP fields? 406 - Malware Analysis Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Initial Analysis (command 3)

## Tools

python, file, wireshark

## Phases

### analysis: Initial Analysis

For this challenge, the players were given a .pacapng file. Oppening with wireshark will reveal a bunch of TCP streams followed by multiple corrupted ones. As a first step, we analyse the TCP streams with the follow TCP stream option on wireshark. The first useful stream is the third one Following the next streams reveals a convesation about sending the office server's password securely and hintng to the IP fields section. This conversation goes on until stream 15, and from there on, the TCP str

Documented artifact:
Hey, what's the password for the server again?

Not something I can just say here.

You can send it in a safe way, right?

I’ve got a way, but you need to think outside the box.

Outside the box? What do you mean?

Just look closely. Sometimes, things aren't where you'd expect.

Hmm, that sounds cryptic.

Let's just say, the important info isn't always in plain sight.

Okay, I'll figure it out... Should I be checking somewhere specific?

The Ip packets got different fields don't they?

Bro you know I'm not that good in networking.

Just take a look at the fields you'll get it

Ok same port?

Yes.

**Expected:** reveal a bunch of TCP streams followed by multiple corrupted ones.

### analysis: Initial Analysis (command 2)

For this challenge, the players were given a .pacapng file. Oppening with wireshark will reveal a bunch of TCP streams followed by multiple corrupted ones. As a first step, we analyse the TCP streams with the follow TCP stream option on wireshark. The first useful stream is the third one Following the next streams reveals a convesation about sending the office server's password securely and hintng to the IP fields section. This conversation goes on until stream 15, and from there on, the TCP str

```py
from scapy.all import rdpcap, IP, TCP

def extract_ID(pcap_file):
    packets = rdpcap(pcap_file)
    flag = ""

    for packet in packets:
        if packet.haslayer(IP) and packet.haslayer(TCP):
            if packet[TCP].dport == 12345:
                ip_id = packet[IP].id
                flag += str(ip_id) + " "

    print(f"Extracted IDs: {flag}")

pcap_file = "cap.pcapng"

extract_ID(pcap_file)
```

**Expected:** reveal a bunch of TCP streams followed by multiple corrupted ones.

### analysis: Initial Analysis (command 3)

For this challenge, the players were given a .pacapng file. Oppening with wireshark will reveal a bunch of TCP streams followed by multiple corrupted ones. As a first step, we analyse the TCP streams with the follow TCP stream option on wireshark. The first useful stream is the third one Following the next streams reveals a convesation about sending the office server's password securely and hintng to the IP fields section. This conversation goes on until stream 15, and from there on, the TCP str

```bash
Extracted IDs: 83 101 99 117 114 105 110 101 116 115 123 83 101 110 115 49 116 49 118 101 95 100 52 116 52 95 48 118 101 114 95 73 80 63 63 125
```

**Expected:** reveal a bunch of TCP streams followed by multiple corrupted ones.

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Forensics/IP fields/readme.md`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Forensics/IP%20fields/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
