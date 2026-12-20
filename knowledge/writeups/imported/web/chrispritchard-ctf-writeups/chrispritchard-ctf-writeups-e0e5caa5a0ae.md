# Kioptrix: 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DACC4937D6BA1267`
> Repository: ChrisPritchard/ctf-writeups
> Original path: vulnhub/wip-kioptrix-1.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/vulnhub/wip-kioptrix-1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I had tried this one before, but had failed to get it to work. Not even able to get it to run. Not sure entirely what I fixed to get it running this time, but I'll document the steps in case they're helpful. I use virtualbox on Windows 10. I tend to do vulnhub VMs by running the VM in one instance and Kali next to it in another. My windows PC is a beast, and so I have no issue running these VMs performance or space wise. 1. Kioptrix: 1 is a VMWare VM. It comes down in a .rar, which I extracted, revealing a VMDK file. 2. I create a new VM in virtual box (normally I import the .ova, not possible here), and select the VMDK as the harddrive 3. For network settings, I set both Kali and the Kioptr

## Concept

I had tried this one before, but had failed to get it to work. Not even able to get it to run. Not sure entirely what I fixed to get it running this time, but I'll document the steps in case they're helpful. I use virtualbox on Windows 10. I tend to do vulnhub VMs by running the VM in one instance and Kali next to it in another. My windows PC is a beast, and so I have no issue running these VMs performance or space wise. 1. Kioptrix: 1 is a VMWare VM. It comes down in a .rar, which I extracted, revealing a VMDK file. 2. I create a new VM in virtual box (normally I import the .ova, not possible here), and select the VMDK as the harddrive 3. For network settings, I set both Kali and the Kioptr

## Objective

Reproduce the documented solution for Kioptrix: 1 and recover the flag.

## Prerequisites

- I had tried this one before, but had failed to get it to work. Not even able to get it to run. Not sure entirely what I fixed to get it running this time, but I'll document the steps in case they're helpful. I use virtualbox on Windows 10. I tend to do vulnhub VMs by running the VM in one instance and Kali next to it in another. My windows PC is a beast, and so I have no issue running these VMs pe

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon

## Tools

nmap, dirb, file, openssl

## Phases

### recon: Recon

Nmap -p- reveals: A full scan (-T4 -A) revealed: A dirb on the website at 80 reveals: This reveals three things installed on the apache website: Module mod_perl (whose index page also suggests this is Apache 1.3b5) (under manual/mod) Multi Router Traffic Grapher (MRTG 2.9.6) (under /mrtg) Webalizer Version 2.01 (under /usage)

Documented artifact:
---- Scanning URL: http://{target_ip}/ ----
+ http://{target_ip}/~operator (CODE:403|SIZE:273)                                                                                                                            
+ http://{target_ip}/~root (CODE:403|SIZE:269)                                                                                                                                
+ http://{target_ip}/cgi-bin/ (CODE:403|SIZE:272)                                                                                                                             
+ http://{target_ip}/index.html (CODE:200|SIZE:2890)                                                                                                                          
==> DIRECTORY: http://{target_ip}/manual/                                                                                                                                     
==> DIRECTORY: http://{target_ip}/mrtg/                                                                                                                                       
==> DIRECTORY: http://{target_ip}/usage/

**Expected:** PORT      STATE SERVICE
22/tcp    open  ssh
80/tcp    open  http
111/tcp   open  rpcbind
139/tcp   open  netbios-ssn
443/tcp   open  https
32768/tcp open  filenet-tms
...
PORT      STATE SERVICE     VERSION
22/tcp    open  ssh         OpenSSH 2.9p2 (protocol 1.99)
| ssh-hostkey: 
|   1024 b8:74:6c:db:fd:8b:e6:66:e9:2a:2b:df:5e:6f:64:86 (RSA1)
|   1024 8f:8e:5b:81:ed:21:ab:c1:80:e1:57:a3:3c:85:c4:71 (DSA)
|_  1024 ed:4e:a9:4a:06:14:ff:15:14:ce:da:3a:80:db:e2:81 (RSA)
|_sshv1: Server supports SSHv1
80/tcp    open  http        Apache httpd 1.3.20 ((Unix)  (Red-Hat/Linux) mod_ssl/2.8.4 OpenSSL/0.9.6b)
| http-methods: 
|_  Potentially risky methods: TRACE
|_http-server-header: Apache/1.3.20 (Unix)  (Red-Hat/Linux) mod_ssl/2.8.4 OpenSSL/0.9.6b
|_http-title: Test Page for the Apache Web Server on Red Hat Linux
111/tcp   open  rpcbind     2 (RPC #100000)
139/tcp   open  netbios-ssn Samba smbd (workgroup: MYGROUP)
443/tcp   open  ssl/https   Apache/1.3.20 (Unix)  (Red-Hat/Linux) mod_ssl/2.8.4 OpenSSL/0.9.6b
|_http-server-header: Apache/1.3.20 (Unix)  (Red-Hat/Linux) mod_ssl/2.8.4 OpenSSL/0.9.6b
|_http-title: 400 Bad Request
|_ssl-date: 2020-04-12T01:56:50+00:00;

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `vulnhub/wip-kioptrix-1.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/vulnhub/wip-kioptrix-1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
