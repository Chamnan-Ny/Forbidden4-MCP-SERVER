# Reconnaissance

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FE0B63D41124E744`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/HackTheBox/PC/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/PC/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTFs
**Difficulty:** 

## Description

sudo nmap -sC -sV Based on some of the fingerprint strings ("DNSStatusRequestTCP", "Kerberos", "SMBProgNeg", "X11Probe") and the port of 50051, this looks like it is a gRPC app. When we try to connect with nc {target_ip} 50051 we get some binary data back and not much else

## Concept

sudo nmap -sC -sV Based on some of the fingerprint strings ("DNSStatusRequestTCP", "Kerberos", "SMBProgNeg", "X11Probe") and the port of 50051, this looks like it is a gRPC app. When we try to connect with nc {target_ip} 50051 we get some binary data back and not much else

## Objective

Reproduce the documented solution for Reconnaissance and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap
- grpc
- grpc (command 2)
- grpc (command 3)

## Tools

nmap, curl, netcat, python, strings, file

## Phases

### analysis: nmap

sudo nmap -sC -sV Based on some of the fingerprint strings ("DNSStatusRequestTCP", "Kerberos", "SMBProgNeg", "X11Probe") and the port of 50051, this looks like it is a gRPC app. When we try to connect with nc {target_ip} 50051 we get some binary data back and not much else

**Expected:** PORT      STATE SERVICE VERSION
22/tcp    open  ssh     OpenSSH 8.2p1 Ubuntu 4ubuntu0.7 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   3072 91bf44edea1e3224301f532cea71e5ef (RSA)
|   256 8486a6e204abdff71d456ccf395809de (ECDSA)
|_  256 1aa89572515e8e3cf180f542fd0a281c (ED25519)
50051/tcp open  unknown
1 service unrecognized despite returning data. If you know the service/version, please submit the following fingerprint at https://nmap.org/cgi-bin/submit.cgi?new-service :
SF-Port50051-TCP:V=7.93%I=7%D=5/27%Time=6471C184%P=x86_64-pc-linux-gnu%r(N
SF:ULL,2E,"\0\0\x18\x04\0\0\0\0\0\0\x04\0\?\xff\xff\0\x05\0\?\xff\xff\0\x0
SF:6\0\0\x20\0\xfe\x03\0\0\0\x01\0\0\x04\x08\0\0\0\0\0\0\?\0\0")%r(Generic
SF:Lines,2E,"\0\0\x18\x04\0\0\0\0\0\0\x04\0\?\xff\xff\0\x05\0\?\xff\xff\0\
SF:x06\0\0\x20\0\xfe\x03\0\0\0\x01\0\0\x04\x08\0\0\0\0\0\0\?\0\0")%r(GetRe
SF:quest,2E,"\0\0\x18\x04\0\0\0\0\0\0\x04\0\?\xff\xff\0\x05\0\?\xff\xff\0\
SF:x06\0\0\x20\0\xfe\x03\0\0\0\x01\0\0\x04\x08\0\0\0\0\0\0\?\0\0")%r(HTT

### analysis: grpc

I tried a couple terminal-based tools for interacting with gRPC, but none of them were nearly as easy as [grpcui] We need to use the plaintext switch since the traffic isn't over tls. grpcui -plaintext {target_ip}:50051 Once we're connected, we can see a service called SimpleApp that has three methods: getInfo LoginUser CreateUser We can create a user with any credentials and then we can send a request to LoginUser with the new credentials, which gives us an id and a jwt as a response. When we

Documented artifact:
{
  "message": "Will update soon."
}

**Expected:** gives us an id and a jwt as a response.

### analysis: grpc (command 2)

I tried a couple terminal-based tools for interacting with gRPC, but none of them were nearly as easy as [grpcui] We need to use the plaintext switch since the traffic isn't over tls. grpcui -plaintext {target_ip}:50051 Once we're connected, we can see a service called SimpleApp that has three methods: getInfo LoginUser CreateUser We can create a user with any credentials and then we can send a request to LoginUser with the new credentials, which gives us an id and a jwt as a response. When we

```bash
884 ; ping {target_ip}
```

**Expected:** gives us an id and a jwt as a response.

### analysis: grpc (command 3)

I tried a couple terminal-based tools for interacting with gRPC, but none of them were nearly as easy as [grpcui] We need to use the plaintext switch since the traffic isn't over tls. grpcui -plaintext {target_ip}:50051 Once we're connected, we can see a service called SimpleApp that has three methods: getInfo LoginUser CreateUser We can create a user with any credentials and then we can send a request to LoginUser with the new credentials, which gives us an id and a jwt as a response. When we

```python
Unexpected : You can only execute one statement at a time.
```

**Expected:** gives us an id and a jwt as a response.

### exploitation: SQL injection

Almost all of my payloads were based on this PayloadAllTheThings cheatsheet. I tried variations of including/excluding a single quote and a comment at the end of the query. The following are payloads and responses that worked for me (in the order that I used them):

Documented artifact:
884 union select group_concat(sqlite_version())

### exploitation: SQL injection (command 2)

Almost all of my payloads were based on this PayloadAllTheThings cheatsheet. I tried variations of including/excluding a single quote and a comment at the end of the query. The following are payloads and responses that worked for me (in the order that I used them):

Documented artifact:
{
  "message": "3.31.1"
}

### exploitation: SQL injection (command 3)

Almost all of my payloads were based on this PayloadAllTheThings cheatsheet. I tried variations of including/excluding a single quote and a comment at the end of the query. The following are payloads and responses that worked for me (in the order that I used them):

Documented artifact:
884 union select group_concat(tbl_name) from sqlite_master where type='table' and tbl_name not like 'sqlite%'

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/HackTheBox/PC/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/PC/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
