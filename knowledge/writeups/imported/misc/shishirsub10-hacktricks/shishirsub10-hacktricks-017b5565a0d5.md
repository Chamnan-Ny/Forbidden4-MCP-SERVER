# 554,8554 - Pentesting RTSP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9E32C4CCB0ACA5FE`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/554-8554-pentesting-rtsp.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/554-8554-pentesting-rtsp.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

From wikipedia: The Real Time Streaming Protocol (RTSP) is a network control protocol designed for use in entertainment and communications systems to control streaming media servers. The protocol is used for establishing and controlling media sessions between end points. Clients of media servers issue VHS-style commands, such as play, record and pause, to facilitate real-time control of the media streaming from the server to a client (Video On Demand) or from a client to the server (Voice Recording). The transmission of streaming data itself is not a task of RTSP. Most RTSP servers use the Real-time Transport Protocol (RTP) in conjunction with Real-time Control Protocol (RTCP) for media stre

## Concept

From wikipedia: The Real Time Streaming Protocol (RTSP) is a network control protocol designed for use in entertainment and communications systems to control streaming media servers. The protocol is used for establishing and controlling media sessions between end points. Clients of media servers issue VHS-style commands, such as play, record and pause, to facilitate real-time control of the media streaming from the server to a client (Video On Demand) or from a client to the server (Voice Recording). The transmission of streaming data itself is not a task of RTSP. Most RTSP servers use the Real-time Transport Protocol (RTP) in conjunction with Real-time Control Protocol (RTCP) for media stre

## Objective

Reproduce the documented solution for 554,8554 - Pentesting RTSP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Key Details
- Enumeration

## Tools

nmap, python

## Phases

### analysis: Basic Information

From wikipedia: The Real Time Streaming Protocol (RTSP) is a network control protocol designed for use in entertainment and communications systems to control streaming media servers. The protocol is used for establishing and controlling media sessions between end points. Clients of media servers issue VHS-style commands, such as play, record and pause, to facilitate real-time control of the media streaming from the server to a client (Video On Demand) or from a client to the server (Voice Record

**Expected:** PORT    STATE SERVICE
554/tcp open  rtsp

### analysis: Key Details

RTSP is similar to HTTP but designed specifically for media streaming. It's defined in a straightforward specification which can be found here: RTSP – RFC2326 Devices might allow unauthenticated or authenticated access. To check, a "DESCRIBE" request is sent. A basic example is shown below: DESCRIBE rtsp://: RTSP/1.0\r\nCSeq: 2\r Remember, the correct formatting includes a double "\r\n" for a consistent response. A "200 OK" response indicates unauthenticated access, while "401 Unauthorized" sign

```python
import socket
req = "DESCRIBE rtsp://: RTSP/1.0\r\nCSeq: 2\r\nAuthorization: Basic YWRtaW46MTIzNA==\r\n\r\n"
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("{target_ip}", 554))
s.sendall(req)
data = s.recv(1024)
print(data)
```

**Expected:** shown below: DESCRIBE rtsp://: RTSP/1.

### enumeration: Enumeration

Lets get information about valid methods and URLs are supported and try to brute-force the access (if needed) to get access to the content.

```bash
nmap -sV --script "rtsp-*" -p
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/554-8554-pentesting-rtsp.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/554-8554-pentesting-rtsp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
