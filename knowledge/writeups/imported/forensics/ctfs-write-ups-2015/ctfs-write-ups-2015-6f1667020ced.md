# ASIS Quals CTF 2015: Broken Heart

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A050B19D6BDAA27`
> Repository: ctfs/write-ups-2015
> Original path: asis-quals-ctf-2015/forensic/broken-heart/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/forensic/broken-heart/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Asis Quals CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on these writeups: We are given a pcap-ng capture file: Looking at the type of network protocols used in the transmission, we see a bunch of mostly TCP, DNS and HTTP Requests: Looking at the HTTP requests, we see that a file named LoiRLUoq was requested and transmitted in several parts: From the tshark examination, it seems like the parts were transmitted from the ip {target_ip} to {target_ip}. We can extract these parts using tcpflow: Since we only need data transmitted from {target_ip} to {target_ip}, we only care about the files beginning with {target_ip}. We look at the Content-Range field of each HTTP Response to see how big the transmitted

## Concept

by polym This writeup is based on these writeups: We are given a pcap-ng capture file: Looking at the type of network protocols used in the transmission, we see a bunch of mostly TCP, DNS and HTTP Requests: Looking at the HTTP requests, we see that a file named LoiRLUoq was requested and transmitted in several parts: From the tshark examination, it seems like the parts were transmitted from the ip {target_ip} to {target_ip}. We can extract these parts using tcpflow: Since we only need data transmitted from {target_ip} to {target_ip}, we only care about the files beginning with {target_ip}. We look at the Content-Range field of each HTTP Response to see how big the transmitted

## Objective

Reproduce the documented solution for ASIS Quals CTF 2015: Broken Heart and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, strings, file, tshark

## Phases

### analysis: Write-up

by polym This writeup is based on these writeups: We are given a pcap-ng capture file: Looking at the type of network protocols used in the transmission, we see a bunch of mostly TCP, DNS and HTTP Requests: Looking at the HTTP requests, we see that a file named LoiRLUoq was requested and transmitted in several parts: From the tshark examination, it seems like the parts were transmitted from the ip {target_ip} to {target_ip}. We can extract these parts using tcpflow: Since we only need data

```bash
file myheart_7cb6daec0c45b566b9584f98642a7123
myheart_7cb6daec0c45b566b9584f98642a7123: pcap-ng capture file - version 1.0
```

**Expected:** $ tcpflow -r myheart_7cb6daec0c45b566b9584f98642a7123
$ ls -1
{target_ip}.00080-{target_ip}.54391
{target_ip}.00080-{target_ip}.54392
{target_ip}.00080-{target_ip}.54393
[...]
{target_ip}.00080-{target_ip}.54414
{target_ip}.00080-{target_ip}.54415
{target_ip}.54391-{target_ip}.00080
{target_ip}.54392-{target_ip}.00080
[...]
{target_ip}.54414-{target_ip}.00080
{target_ip}.54415-{target_ip}.00080
alerts.txt
myheart_7cb6daec0c45b566b9584f98642a7123
report.xml
...
$ tesseract tcpstream.png ./out
[...]
$ cat out.txt
<REDACTED_FLAG>

### analysis: Write-up (command 2)

by polym This writeup is based on these writeups: We are given a pcap-ng capture file: Looking at the type of network protocols used in the transmission, we see a bunch of mostly TCP, DNS and HTTP Requests: Looking at the HTTP requests, we see that a file named LoiRLUoq was requested and transmitted in several parts: From the tshark examination, it seems like the parts were transmitted from the ip {target_ip} to {target_ip}. We can extract these parts using tcpflow: Since we only need data

```bash
tshark -r myheart_7cb6daec0c45b566b9584f98642a7123  | awk '{print $7}' | sort | uniq -c | sort -n
   1 BROWSER
   2 ARP
   7 DHCPv6
  30 HTTP
  92 DNS
3044 TCP
```

**Expected:** $ tcpflow -r myheart_7cb6daec0c45b566b9584f98642a7123
$ ls -1
{target_ip}.00080-{target_ip}.54391
{target_ip}.00080-{target_ip}.54392
{target_ip}.00080-{target_ip}.54393
[...]
{target_ip}.00080-{target_ip}.54414
{target_ip}.00080-{target_ip}.54415
{target_ip}.54391-{target_ip}.00080
{target_ip}.54392-{target_ip}.00080
[...]
{target_ip}.54414-{target_ip}.00080
{target_ip}.54415-{target_ip}.00080
alerts.txt
myheart_7cb6daec0c45b566b9584f98642a7123
report.xml
...
$ tesseract tcpstream.png ./out
[...]
$ cat out.txt
<REDACTED_FLAG>

### analysis: Write-up (command 3)

by polym This writeup is based on these writeups: We are given a pcap-ng capture file: Looking at the type of network protocols used in the transmission, we see a bunch of mostly TCP, DNS and HTTP Requests: Looking at the HTTP requests, we see that a file named LoiRLUoq was requested and transmitted in several parts: From the tshark examination, it seems like the parts were transmitted from the ip {target_ip} to {target_ip}. We can extract these parts using tcpflow: Since we only need data

```bash
tshark -r myheart_7cb6daec0c45b566b9584f98642a7123 'http'
 11 2015-04-12 12:15:24.004110 {target_ip} -> {target_ip} HTTP 226 GET /LoiRLUoq HTTP/1.1
 85 2015-04-12 12:15:24.538424 {target_ip} -> {target_ip} HTTP 10358 Continuation
192 2015-04-12 12:15:35.028034 {target_ip} -> {target_ip} HTTP 225 GET /LoiRLUoq HTTP/1.1
194 2015-04-12 12:15:35.088198 {target_ip} -> {target_ip} HTTP 2630 HTTP/1.1 206 Partial Content  (application/octet-stream)
[...]
2890 2015-04-12 12:17:51.394972 {target_ip} -> {target_ip} HTTP 224 GET /LoiRLUoq HTTP/1.1
3060 2015-04-12 12:17:57.021329 {target_ip} -> {target_ip} HTTP 226 GET /LoiRLUoq HTTP/1.1
3062 2015-04-12 12:17:57.086697 {target_ip} -> {target_ip} HTTP 4155 HTTP/1.1 206 Partial Content  (application/octet-stream)
```

**Expected:** $ tcpflow -r myheart_7cb6daec0c45b566b9584f98642a7123
$ ls -1
{target_ip}.00080-{target_ip}.54391
{target_ip}.00080-{target_ip}.54392
{target_ip}.00080-{target_ip}.54393
[...]
{target_ip}.00080-{target_ip}.54414
{target_ip}.00080-{target_ip}.54415
{target_ip}.54391-{target_ip}.00080
{target_ip}.54392-{target_ip}.00080
[...]
{target_ip}.54414-{target_ip}.00080
{target_ip}.54415-{target_ip}.00080
alerts.txt
myheart_7cb6daec0c45b566b9584f98642a7123
report.xml
...
$ tesseract tcpstream.png ./out
[...]
$ cat out.txt
<REDACTED_FLAG>

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `asis-quals-ctf-2015/forensic/broken-heart/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/forensic/broken-heart/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
