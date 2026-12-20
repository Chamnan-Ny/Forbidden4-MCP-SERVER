# Pentesting gRPC-Web

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8630212E7CFE6508`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/grpc-web-pentest.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/grpc-web-pentest.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

gRPC-Web uses Content-Type: application/grpc-web-text in requests which is kind of protobuf in base64 encoded form, you can use gprc-coder tool ,and you can also install its Burp Suite Extension.

## Concept

gRPC-Web uses Content-Type: application/grpc-web-text in requests which is kind of protobuf in base64 encoded form, you can use gprc-coder tool ,and you can also install its Burp Suite Extension.

## Objective

Reproduce the documented solution for Pentesting gRPC-Web and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Manual with gGRPC Coder Tool
- Manual with gGRPC Coder Tool** (command 2)
- Manual with gGRPC Coder Tool** (command 3)
- Analysing gRPC-Web Javascript Files

## Tools

burpsuite, python, file

## Phases

### analysis: **Manual with gGRPC Coder Tool**

1. First decode the payload:

```bash
echo "AAAAABYSC0FtaW4gTmFzaXJpGDY6BVhlbm9u" | python3 grpc-coder.py --decode --type grpc-web-text | protoscope > out.txt
```

**Expected:** AAAAADoSFkFtaW4gTmFzaXJpIFhlbm9uIEdSUEMYNjoePHNjcmlwdD5hbGVydChvcmlnaW4pPC9zY3JpcHQ+

### analysis: **Manual with gGRPC Coder Tool** (command 2)

1. First decode the payload:

Documented artifact:
nano out.txt
2: {"Amin Nasiri Xenon GRPC"}
3: 54
7: {"alert(origin)"}

**Expected:** AAAAADoSFkFtaW4gTmFzaXJpIFhlbm9uIEdSUEMYNjoePHNjcmlwdD5hbGVydChvcmlnaW4pPC9zY3JpcHQ+

### analysis: **Manual with gGRPC Coder Tool** (command 3)

1. First decode the payload:

```bash
protoscope -s out.txt | python3 grpc-coder.py --encode --type grpc-web-text
```

**Expected:** AAAAADoSFkFtaW4gTmFzaXJpIFhlbm9uIEdSUEMYNjoePHNjcmlwdD5hbGVydChvcmlnaW4pPC9zY3JpcHQ+

### analysis: **Analysing gRPC-Web Javascript Files**

There is at least one Javascript file in every gRPC-Web application. You can analyse the file to find new messages, endpoints and services. Try using gRPC-Scan tool. 1. Download the Javascript gRPC-Web File 2. Scan it with grpc-scan.py:

```bash
python3 grpc-scan.py --file main.js
```

### analysis: **Analysing gRPC-Web Javascript Files** (command 2)

There is at least one Javascript file in every gRPC-Web application. You can analyse the file to find new messages, endpoints and services. Try using gRPC-Scan tool. 1. Download the Javascript gRPC-Web File 2. Scan it with grpc-scan.py:

Documented artifact:
Output:
Found Endpoints:
  /grpc.gateway.testing.EchoService/Echo
  /grpc.gateway.testing.EchoService/EchoAbort
  /grpc.gateway.testing.EchoService/NoOp
  /grpc.gateway.testing.EchoService/ServerStreamingEcho
  /grpc.gateway.testing.EchoService/ServerStreamingEchoAbort

Found Messages:

grpc.gateway.testing.EchoRequest:
+------------+--------------------+--------------+
| Field Name |     Field Type     | Field Number |
+============+====================+==============+
| Message    | Proto3StringField  | 1            |
+------------+--------------------+--------------+
| Name       | Proto3StringField  | 2            |
+------------+--------------------+--------------+
| Age        | Proto3IntField     | 3            |
+------------+--------------------+--------------+
| IsAdmin    | Proto3BooleanField | 4            |
+------------+--------------------+--------------+
| Weight     | Proto3FloatField   | 5            |
+------------+--------------------+--------------+
| Test       | Proto3StringField  | 6            |
+------------+--------------------+--------------+
| Test2      | Proto3StringField  | 7            |
+------------+--------------------+--------------+
| Test3

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/grpc-web-pentest.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/grpc-web-pentest.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
