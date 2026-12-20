# ASIS Cyber Security Contest Quals 2014: Toq-Toq

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10653B23AF4C4104`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-quals-2014/toq-toq/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/toq-toq/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Asis CTF Quals 2014
**Difficulty:** 

## Description

The provided file contains a pcap file. After a quick packet search with Wireshark for the string flag in the packet bytes we found some directory listings of a web server, each serving a part of the flag. Here’s all of them: Sadly, navigating to these pages with a web browser results in a timeout. Then we thought the “toq toq” challenge name might be a wordplay on “knock knock”, so port knocking might be needed to open the ports to the webservers. Using the Wireshark filter ip.dst=={target_ip} a pattern emerges. Right before the webserver is contacted for each request, multiple SYN packets are sent to different ports. Feeding these port sequences to a port knocking script indeed opens the

## Concept

The provided file contains a pcap file. After a quick packet search with Wireshark for the string flag in the packet bytes we found some directory listings of a web server, each serving a part of the flag. Here’s all of them: Sadly, navigating to these pages with a web browser results in a timeout. Then we thought the “toq toq” challenge name might be a wordplay on “knock knock”, so port knocking might be needed to open the ports to the webservers. Using the Wireshark filter ip.dst=={target_ip} a pattern emerges. Right before the webserver is contacted for each request, multiple SYN packets are sent to different ports. Feeding these port sequences to a port knocking script indeed opens the

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Quals 2014: Toq-Toq and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, file, wireshark

## Phases

### analysis: Write-up

The provided file contains a pcap file. After a quick packet search with Wireshark for the string flag in the packet bytes we found some directory listings of a web server, each serving a part of the flag. Here’s all of them: Sadly, navigating to these pages with a web browser results in a timeout. Then we thought the “toq toq” challenge name might be a wordplay on “knock knock”, so port knocking might be needed to open the ports to the webservers. Using the Wireshark filter ip.dst=={target_ip}

Documented artifact:
first_part_of_flag
second_part_of_flag
third_part_of_flag
fourth_part_of_flag
last_part_of_flag

### analysis: Write-up (command 2)

The provided file contains a pcap file. After a quick packet search with Wireshark for the string flag in the packet bytes we found some directory listings of a web server, each serving a part of the flag. Here’s all of them: Sadly, navigating to these pages with a web browser results in a timeout. Then we thought the “toq toq” challenge name might be a wordplay on “knock knock”, so port knocking might be needed to open the ports to the webservers. Using the Wireshark filter ip.dst=={target_ip}

```python
#!/usr/bin/python
# modified version of Eindbazen’s port knocking script

from scapy.all import *
import urllib2

host = "{target_ip}"

def doPortKnocking(ports, weburl):
  conf.verb = 0
  for dport in range(0, len(ports)):
    #print "[*] Knocking on "+host+": " , ports[dport]
    ip = IP(dst=host)
    port = 39367
    SYN = ip/TCP(sport=port, dport=ports[dport], flags="S", window=2048, options=[('MSS',1460)], seq=0)
    send(SYN)
  response = urllib2.urlopen(weburl)
  html = response.read()
  print html
  response.close() # best practice to close the file

ports = [9264, 11780, 2059, 8334]
print "First part:"
doPortKnocking(ports, 'http://{target_ip}:24931/first_part_of_flag')

ports = [42304, 53768, 3297, 8334]
print "Second part:"
doPortKnocking(ports, 'http://{target_ip}:19760/second_part_of_flag')

ports = [23106, 4250, 62532, 11655, 33844]
print "Third part:"
doPortKnocking(ports, 'http://{target_ip}:3695/third_part_of_flag')

ports = [49377, 48116, 54900, 8149]
print "Fourth part:"
doPortKnocking(ports, 'http://{target_ip}:31054/fourth_part_of_flag')

ports = [16340, 59991, 37429, 60012, 15397, 21864, 12923, 8799]
print "Last part:"
doPortKnocking(ports, 'http://{target_ip}:8799/last_part_of_flag')
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-quals-2014/toq-toq/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/toq-toq/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
