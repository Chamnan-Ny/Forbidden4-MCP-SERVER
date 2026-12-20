# WinnieThePwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C61CB8F1017717AE`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/boot2root/PotatoHead (user)/WinnieThePwn/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/boot2root/PotatoHead%20(user)/WinnieThePwn/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

I started by portscanning the box with nmap to map out what ports/services where exposed. From the challenge description we can tell that its Windows because of the format of the filepath to the flag, i therefore set the -Pn to skip host discovery, which tells nmap to assume that the host is up, because Windows machines typically block things like ICMP echo requests (ping) and small TCP probes that are used during host discovery. I got the following output from nmap: From the output this looked like a Windows Server. I saw that 445 (SMB) was open, and checked wether anonymous access to smb shares were allowed with smbclient. -L is used for listing available shares on the host and -N makes sm

## Concept

I started by portscanning the box with nmap to map out what ports/services where exposed. From the challenge description we can tell that its Windows because of the format of the filepath to the flag, i therefore set the -Pn to skip host discovery, which tells nmap to assume that the host is up, because Windows machines typically block things like ICMP echo requests (ping) and small TCP probes that are used during host discovery. I got the following output from nmap: From the output this looked like a Windows Server. I saw that 445 (SMB) was open, and checked wether anonymous access to smb shares were allowed with smbclient. -L is used for listing available shares on the host and -N makes sm

## Objective

Reproduce the documented solution for WinnieThePwn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Writeup (command 2)
- Writeup (command 3)

## Tools

nmap, file, smbclient

## Phases

### analysis: Writeup

I started by portscanning the box with nmap to map out what ports/services where exposed. From the challenge description we can tell that its Windows because of the format of the filepath to the flag, i therefore set the -Pn to skip host discovery, which tells nmap to assume that the host is up, because Windows machines typically block things like ICMP echo requests (ping) and small TCP probes that are used during host discovery. I got the following output from nmap: From the output this looked

```bash
nmap -A -p- -Pn -T4 {target_ip}
```

**Expected:** Starting Nmap 7.95 ( https://nmap.org ) at 2025-11-08 11:57 CET
Stats: 0:00:42 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 92.67% done; ETC: 11:57 (0:00:00 remaining)
Stats: 0:00:48 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 98.88% done; ETC: 11:58 (0:00:00 remaining)
Stats: 0:01:06 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 99.90% done; ETC: 11:58 (0:00:00 remaining)
Stats: 0:01:15 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 99.90% done; ETC: 11:58 (0:00:00 remaining)
Nmap scan report for {target_ip}
Host is up (0.062s latency).
Not shown: 993 filtered tcp ports (no-response)
PORT     STATE SERVICE       VERSION
80/tcp   open  http          Microsoft HTTPAPI httpd 2.0 (SSDP/UPnP)
|_http-server-header: Microsoft-IIS/10.0
|_http-title: Potato Head, Sandnes
135/tcp  open  msrpc         Microsoft Windows RPC
139/tcp  open  netbios-ssn   Microsoft Windo

### analysis: Writeup (command 2)

I started by portscanning the box with nmap to map out what ports/services where exposed. From the challenge description we can tell that its Windows because of the format of the filepath to the flag, i therefore set the -Pn to skip host discovery, which tells nmap to assume that the host is up, because Windows machines typically block things like ICMP echo requests (ping) and small TCP probes that are used during host discovery. I got the following output from nmap: From the output this looked

```bash
smbclient -L //{target_ip}/ -N
```

**Expected:** Starting Nmap 7.95 ( https://nmap.org ) at 2025-11-08 11:57 CET
Stats: 0:00:42 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 92.67% done; ETC: 11:57 (0:00:00 remaining)
Stats: 0:00:48 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 98.88% done; ETC: 11:58 (0:00:00 remaining)
Stats: 0:01:06 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 99.90% done; ETC: 11:58 (0:00:00 remaining)
Stats: 0:01:15 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 99.90% done; ETC: 11:58 (0:00:00 remaining)
Nmap scan report for {target_ip}
Host is up (0.062s latency).
Not shown: 993 filtered tcp ports (no-response)
PORT     STATE SERVICE       VERSION
80/tcp   open  http          Microsoft HTTPAPI httpd 2.0 (SSDP/UPnP)
|_http-server-header: Microsoft-IIS/10.0
|_http-title: Potato Head, Sandnes
135/tcp  open  msrpc         Microsoft Windows RPC
139/tcp  open  netbios-ssn   Microsoft Windo

### analysis: Writeup (command 3)

I started by portscanning the box with nmap to map out what ports/services where exposed. From the challenge description we can tell that its Windows because of the format of the filepath to the flag, i therefore set the -Pn to skip host discovery, which tells nmap to assume that the host is up, because Windows machines typically block things like ICMP echo requests (ping) and small TCP probes that are used during host discovery. I got the following output from nmap: From the output this looked

Documented artifact:
Sharename       Type      Comment
	---------       ----      -------
	ADMIN$          Disk      Remote Admin
	Backup          Disk      Backup Share
	C$              Disk      Default share
	E$              Disk      Default share
	IPC$            IPC       Remote IPC
SMB1 disabled -- no workgroup available

**Expected:** Starting Nmap 7.95 ( https://nmap.org ) at 2025-11-08 11:57 CET
Stats: 0:00:42 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 92.67% done; ETC: 11:57 (0:00:00 remaining)
Stats: 0:00:48 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 98.88% done; ETC: 11:58 (0:00:00 remaining)
Stats: 0:01:06 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 99.90% done; ETC: 11:58 (0:00:00 remaining)
Stats: 0:01:15 elapsed; 0 hosts completed (1 up), 1 undergoing Script Scan
NSE Timing: About 99.90% done; ETC: 11:58 (0:00:00 remaining)
Nmap scan report for {target_ip}
Host is up (0.062s latency).
Not shown: 993 filtered tcp ports (no-response)
PORT     STATE SERVICE       VERSION
80/tcp   open  http          Microsoft HTTPAPI httpd 2.0 (SSDP/UPnP)
|_http-server-header: Microsoft-IIS/10.0
|_http-title: Potato Head, Sandnes
135/tcp  open  msrpc         Microsoft Windows RPC
139/tcp  open  netbios-ssn   Microsoft Windo

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/boot2root/PotatoHead (user)/WinnieThePwn/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/boot2root/PotatoHead%20(user)/WinnieThePwn/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
