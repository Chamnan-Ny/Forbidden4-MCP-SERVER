# 21 - Pentesting FTP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B16554A888B0889`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-ftp/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-ftp/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

The File Transfer Protocol (FTP) serves as a standard protocol for file transfer across a computer network between a server and a client.\ It is a plain-text protocol that uses as new line character 0x0d 0x0a so sometimes you need to connect using telnet or nc -C. Default Port: 21

## Concept

FileZilla usually binds to local an Administrative service for the FileZilla-Server (port 14147). If you can create a tunnel from your machine to access this port, you can connect to it using a blank password and create a new user for the FTP service.

## Objective

Reproduce the documented solution for 21 - Pentesting FTP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Unauth enum
- Unauth enum (command 2)
- Anonymous login

## Tools

nmap, wget, netcat, file, hydra, openssl

## Phases

### analysis: Basic Information

The File Transfer Protocol (FTP) serves as a standard protocol for file transfer across a computer network between a server and a client.\ It is a plain-text protocol that uses as new line character 0x0d 0x0a so sometimes you need to connect using telnet or nc -C. Default Port: 21

**Expected:** PORT   STATE SERVICE
21/tcp open  ftp

### enumeration: Unauth enum

With nmap You can us the commands HELP and FEAT to obtain some information of the FTP server:

```bash
sudo nmap -sV -p21 -sC -A {target_ip}
```

### enumeration: Unauth enum (command 2)

With nmap You can us the commands HELP and FEAT to obtain some information of the FTP server:

Documented artifact:
HELP
214-The following commands are recognized (* =>'s unimplemented):
214-CWD     XCWD    CDUP    XCUP    SMNT*   QUIT    PORT    PASV    
214-EPRT    EPSV    ALLO*   RNFR    RNTO    DELE    MDTM    RMD     
214-XRMD    MKD     XMKD    PWD     XPWD    SIZE    SYST    HELP    
214-NOOP    FEAT    OPTS    AUTH    CCC*    CONF*   ENC*    MIC*    
214-PBSZ    PROT    TYPE    STRU    MODE    RETR    STOR    STOU    
214-APPE    REST    ABOR    USER    PASS    ACCT*   REIN*   LIST    
214-NLST    STAT    SITE    MLSD    MLST    
214 Direct comments to root@drei.work

FEAT
211-Features:
 PROT
 CCC
 PBSZ
 AUTH TLS
 MFF modify;UNIX.group;UNIX.mode;
 REST STREAM
 MLST modify*;perm*;size*;type*;unique*;UNIX.group*;UNIX.mode*;UNIX.owner*;
 UTF8
 EPRT
 EPSV
 LANG en-US
 MDTM
 SSCN
 TVFS
 MFMT
 SIZE
211 End

STAT
#Info about the FTP server (version, configs, status...)

### analysis: Anonymous login

_anonymous : anonymous_\ _anonymous :_\ _ftp : ftp_

```bash
ftp 
>anonymous
>anonymous
>ls -a # List all files (even hidden) (yes, they could be hidden)
>binary #Set transmission to binary instead of ascii
>ascii #Set transmission to ascii instead of binary
>bye #exit
```

### analysis: Automated

Anon login and bounce FTP checks are perform by default by nmap with -sC option or:

```bash
nmap --script ftp-* -p 21
```

### analysis: Browser connection

You can connect to a FTP server using a browser (like Firefox) using a URL like: Note that if a web application is sending data controlled by a user directly to a FTP server you can send double URL encode %0d%0a (in double URL encode this is %250d%250a) bytes and make the FTP server perform arbitrary actions. One of this possible arbitrary actions is to download content from a users controlled server, perform port scanning or try to talk to other plain-text based services (like http).

```bash
ftp://anonymous:anonymous@{target_ip}
```

### analysis: Download all files from FTP

If your user/password has special characters, the following command can be used:

```bash
wget -m ftp://anonymous:anonymous@{target_ip} #Donwload all
wget -m --no-passive ftp://anonymous:anonymous@{target_ip} #Download all
```

### analysis: Download all files from FTP (command 2)

If your user/password has special characters, the following command can be used:

```bash
wget -r --user="USERNAME" --password=<REDACTED_SECRET>" ftp://server.com/
```

### analysis: HackTricks Automatic Commands

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Do you work in a cybersecurity company? Do you want to see your company advertised in HackTricks? or do you want to have access to the latest version of the PEASS or download HackTricks in PDF? Check the SUBSCRIPTION PLANS! Discover The PEASS Family, our collection of exclusive NFTs Get the official PEASS & HackTricks swag Join the 💬 Discord group or the telegram group or follow me on Twitter 🐦@carlospolopm. Share

Documented artifact:
Protocol_Name: FTP    #Protocol Abbreviation if there is one.
Port_Number:  21     #Comma separated if there is more than one.
Protocol_Description: File Transfer Protocol          #Protocol Abbreviation Spelled out

Entry_1:
  Name: Notes
  Description: Notes for FTP
  Note: |
    Anonymous Login
    -bi     <<< so that your put is done via binary

    wget --mirror 'ftp://ftp_user:UTDRSCH53c"$6hys@{target_ip}'
    ^^to download all dirs and files

    wget --no-passive-ftp --mirror 'ftp://anonymous:anonymous@{target_ip}' 
    if PASV transfer is disabled

    https://book.hacktricks.xyz/pentesting/pentesting-ftp

Entry_2:
  Name: Banner Grab
  Description: Grab FTP Banner via telnet
  Command: telnet -n {IP} 21

Entry_3:
  Name: Cert Grab
  Description: Grab FTP Certificate if existing
  Command: openssl s_client -connect {IP}:21 -starttls ftp

Entry_4:
  Name: nmap ftp
  Description: Anon login and bounce FTP checks are performed
  Command: nmap --script ftp-*

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-ftp/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-ftp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
