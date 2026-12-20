# Sunset 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC36BF18C8F3C758`
> Repository: ChrisPritchard/ctf-writeups
> Original path: vulnhub/02-sunset-1.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/vulnhub/02-sunset-1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Unlike fun with flags, the sunset vms used normal network-assigned ips, so I needed to find where it was first. A bit tricky, since I run a lot of things on my home network, and the machine didn't leap out at me. I got the ips and then started nmapping them to find the target. Ultimately the machine netdiscover identified as PCS Systemtechnik GmbH was the correct one. A nmap -p- identified only 21 and 22 open, with an intense scan revealing:

## Concept

Unlike fun with flags, the sunset vms used normal network-assigned ips, so I needed to find where it was first. A bit tricky, since I run a lot of things on my home network, and the machine didn't leap out at me. I got the ips and then started nmapping them to find the target. Ultimately the machine netdiscover identified as PCS Systemtechnik GmbH was the correct one. A nmap -p- identified only 21 and 22 open, with an intense scan revealing:

## Objective

Reproduce the documented solution for Sunset 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- netdiscover to find the vm, nmap
- Anonymous FTP backup

## Tools

nmap, file, john

## Phases

### recon: netdiscover to find the vm, nmap

Unlike fun with flags, the sunset vms used normal network-assigned ips, so I needed to find where it was first. A bit tricky, since I run a lot of things on my home network, and the machine didn't leap out at me. I got the ips and then started nmapping them to find the target. Ultimately the machine netdiscover identified as PCS Systemtechnik GmbH was the correct one. A nmap -p- identified only 21 and 22 open, with an intense scan revealing:

**Expected:** PORT   STATE SERVICE VERSION
21/tcp open  ftp     pyftpdlib 1.5.5
| ftp-anon: Anonymous FTP login allowed (FTP code 230)
|_-rw-r--r--   1 root     root         1062 Jul 29  2019 backup
| ftp-syst: 
|   STAT: 
| FTP server status:
|  Connected to: {target_ip}:21
|  Waiting for username.
|  TYPE: ASCII; STRUcture: File; MODE: Stream
|  Data connection closed.
|_End of status.
22/tcp open  ssh     OpenSSH 7.9p1 Debian 10 (protocol 2.0)
| ssh-hostkey: 
|   2048 71:bd:fa:c5:8c:88:7c:22:14:c4:20:03:32:36:05:d6 (RSA)
|   256 35:92:8e:16:43:0c:39:88:8e:83:0d:e2:2c:a4:65:91 (ECDSA)
|_  256 45:c5:40:14:49:cf:80:3c:41:4f:bb:22:6c:80:1e:fe (ED25519)

### analysis: Anonymous FTP backup

Connecting to the FTP endpoint, I found a file backup. Its contents look like the contents of a shadow file:

Documented artifact:
CREDENTIALS:                                                                                                                                                                                                       
office:$6$$9ZYTy.VI0M7cG9tVcPl.QZZi2XHOUZ9hLsiCr/avWTajSPHqws7.75I9ZjP4HwLN3Gvio5To4gjBdeDGzhq.X.                                                                                                                  
datacenter:$6$$3QW/J4OlV3naFDbhuksxRXLrkR6iKo4gh.Zx1RfZC2OINKMiJ/6Ffyl33OFtBvCI7S4N1b8vlDylF2hG2N0NN/                                                                                                              
sky:$6$$Ny8IwgIPYq5pHGZqyIXmoVRRmWydH7u2JbaTo.H2kNG7hFtR.pZb94.HjeTK1MLyBxw8PUeyzJszcwfH0qepG0                                                                                                                     
sunset:$6$406THujdibTNu./R$NzquK0QRsbAUUSrHcpR2QrrlU3fA/SJo7sPDPbP3xcCR/lpbgMXS67Y27KtgLZAcJq9KZpEKEqBHFLzFSZ9bo/
space:$6$$4NccGQWPfiyfGKHgyhJBgiadOlP/FM4.Qwl1yIWP28ABx.YuOsiRaiKKU.4A1HKs9XLXtq8qFuC3W6SCE4Ltx/

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `vulnhub/02-sunset-1.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/vulnhub/02-sunset-1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
