# Laboratory - Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-237255D37D8089DE`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Laboratory/laboratory-HTB-WU-noraj.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Laboratory/laboratory-HTB-WU-noraj.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

→ , → , → , → , → , → , , → , → , → , → , → , → , →

## Concept

→ , → , → , → , → , → , , → , → , → , → , → , → , →

## Objective

Reproduce the documented solution for Laboratory - Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Port and service discovery scan with nmap:
- .
- But we could have discovered it with brute-force too:
- 2021-04-18

## Tools

nmap, ffuf, python, strings, file, git, docker

## Phases

### recon: Port and service discovery scan with nmap:

→ ,

```bash
Nmap scan report for {target_ip}
Host is up (0.031s latency).
Not shown: 65532 filtered ports
PORT
STATE SERVICE VERSION
22/tcp open ssh
OpenSSH 8.2p1 Ubuntu 4ubuntu0.1 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|
3072 25:ba:64:8f:79:9d:5d:95:97:2c:1b:b2:5e:9b:55:0d (RSA)
|
256 28:00:89:05:55:f9:a2:ea:3c:7d:70:ea:4d:ea:60:0f (ECDSA)
|_ 256 77:20:ff:e9:46:c0:68:92:1a:0b:21:29:d1:53:aa:87 (ED25519)
80/tcp open http
Apache httpd 2.4.41
| http-methods:
|_ Supported Methods: GET HEAD POST OPTIONS
|_http-server-header: Apache/2.4.41 (Ubuntu)
|_http-title: Did not follow redirect to https://laboratory.htb/
443/tcp open ssl/http Apache httpd 2.4.41 ((Ubuntu))
| http-methods:
|_ Supported Methods: HEAD GET POST OPTIONS
|_http-server-header: Apache/2.4.41 (Ubuntu)
|_http-title: The Laboratory
| ssl-cert: Subject: commonName=laboratory.htb
| Subject Alternative Name: DNS:git.laboratory.htb
| Issuer: commonName=laboratory.htb
| Public Key type: rsa
| Public Key bits: 4096
| Signature Algorithm: sha256WithRSAEncryption
```

**Expected:** # Nmap 7.91 scan initiated Sat Feb 27 21:11:02 2021 as: nmap -sSVC -p- -v -oA nmap_scan
{target_ip}

### analysis: .

→ , , → , →

**Expected:** $ grep lab /etc/hosts
{target_ip} laboratory.htb
...
$ ffuf -u https://laboratory.htb/FUZZ -c -w
/usr/share/seclists/Discovery/Web-Content/raft-medium-files-lowercase.txt -fc 403
...
...
$ ffuf -u https://laboratory.htb/FUZZ -c -w
/usr/share/seclists/Discovery/Web-Content/raft-medium-directories-lowercase.txt -fc 403
...
...
$ ffuf -u https://laboratory.htb/FUZZ -c -w
/usr/share/seclists/Discovery/Web-Content/raft-medium-words-lowercase.txt -fc 403 -e .txt
...
...

### exploitation: But we could have discovered it with brute-force too:

, → , →

**Expected:** $ ffuf -u https://laboratory.htb/ -c -w
/usr/share/seclists/Discovery/Web-Content/raft-medium-words-lowercase.txt -fc 403 -H
...
'Host: FUZZ.laboratory.htb' -fs 7254
...
/'___\ /'___\
/'___\
/\ \__/ /\ \__/ __ __ /\ \__/
\ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
\ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
\ \_\
\ \_\ \ \____/ \ \_\
\/_/
\/_/
\/___/
\/_/
...
v1.3.0-git

### analysis: 2021-04-18

→ , → , → , → , → , → , , → , → , → , → , → , → , →

```python
SECRET_KEY_BASE
no
The
known secret_key_base from the secrets.yml - this skips the arbitrary file read if present
```

**Expected:** Module side effects:
ioc-in-logs
artifacts-on-disk
...
Module stability:
crash-safe
...
Module reliability:
repeatable-session
...
Available targets:
Id Name
-- ----
0
Automatic
...
Check supported:
Yes
...
Basic options:
Name
Current Setting
Required
Description
...
----
---------------
--------
-----------
...
DEPTH
15
yes
Define the max traversal depth
...
PASSWORD
password
no
The
password for the specified username
...
Proxies
no
A
proxy chain of format type:host:port[,type:host:port][...]
...
RHOSTS
{target_ip}
yes
The
target host(s), range CIDR identifier, or hosts file with syntax 'file:'
...
RPORT
443
yes
The
target port (TCP)
...
SECRETS_PATH
/opt/gitlab/embedded/service/gitlab-rails/config/secrets.yml yes
The
path to the secrets.yml file
...
SSL
true
no
Negotiate SSL/TLS for outgoing connections
...
TARGETURI
/users/sign_in
yes
The
path to the vulnerable application
...
USERNAME
noraj
no
The
username to authenticate as
...
VHOST
git.laboratory.htb
no
HTTP server virtual host
...
Payload information:
...
Description:
This module provides remote code execution against GitLab Community
Edition (CE) and Enterprise Edition (EE). It combines an arbitrary
file read to ext

### analysis: And write it to the target:

→ , → ,

**Expected:** $ printf %s 'cmVxdWlyZSAnZXRjJ-
woKVENQX1NUQVRFUyA9IHsgIyAvdXNyL3NyYy9saW51eC9pbmNsdWRlL25ldC90Y3Bfc3RhdGVzLmgKICAnMDAnOiAnVU5LTk9XTicsCiAgJ0ZGJzogJ1VOS05PV04nLAogICcwMSc6ICdFU1RBQkxJU0hFRCcsCiAgJzAyJzogJ1NZTl9TRU5UJywKICAnMDMnOiAnU1lOX1JFQ1YnLAogICcwNCc6ICdGSU5fV0FJVDEnLAogICcwNSc6ICdGSU5fV0FJVDInLAogICcwNic6ICdUSU1FX1dBSVQnLAogICcwNyc6ICdDTE9TRScsCiAgJzA4JzogJ0NMT1NFX1dBSVQnLAogICcwOSc6ICdMQVNUX0FDSycsCiAgJzBBJzogJ0xJU1RFTicsCiAgJzBCJzogJ0NMT1NJTkcnLAogICcwQyc6ICdORVdfU1lOX1JFQ1YnCn0KCmRlZiBkZWNvZGVfYWRkcihhZGRyKQogIGlwLCBwb3J0ID0gYWRkci5zcGxpdCgnOicpCiAgaXAgPSBpcC5zY2FuKC8uezJ9LykubWFwe3x4fHguaGV4LnRvX3N9LnJldmVyc2Uuam9pbignLicpCiAgcG9ydCA9IHBvcnQuaGV4LnRvX3MKICAiI3tpcH06I3twb3J0fSIKZW5kCgpwdXRzICdsb2NhbCBhZGRyZXNzJy5sanVzdCgyMikgKyAncmVtb3RlIGFkZHJlc3MnLmxqdXN0KDIyKSArICdzdGF0ZScubGp1c3QoMTIpICsgJ3VzZXJuYW1lICh1aWQpJwpGaWxlLnJlYWRsaW5lcygnL3Byb2MvbmV0L3RjcCcpLmVhY2hfd2l0aF9pbmRleCBkbyB8bGluZSwgaXwKICBlbnRyeSA9IGxpbmUuc3BsaXQoJyAnKQogIHVubGVzcyBpID09IDAgIyBza2lwIGhlYWRlcnMKICAgIGxhZ
...
| base64 -d > /tmp/mini-netstat.rb

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Laboratory/laboratory-HTB-WU-noraj.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Laboratory/laboratory-HTB-WU-noraj.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
