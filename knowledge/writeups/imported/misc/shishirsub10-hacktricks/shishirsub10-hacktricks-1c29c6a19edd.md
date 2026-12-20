# 23 - Pentesting Telnet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36B089E5FF66BC38`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-telnet.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-telnet.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Telnet is a network protocol that gives users a UNsecure way to access a computer over a network. Default port: 23

## Concept

Telnet is a network protocol that gives users a UNsecure way to access a computer over a network. Default port: 23

## Objective

Reproduce the documented solution for 23 - Pentesting Telnet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Banner Grabbing
- Banner Grabbing** (command 2)
- HackTricks Automatic Commands

## Tools

nmap, netcat, file, wireshark, dig

## Phases

### analysis: **Basic Information**

Telnet is a network protocol that gives users a UNsecure way to access a computer over a network. Default port: 23

**Expected:** 23/tcp open  telnet

### analysis: **Banner Grabbing**

All the interesting enumeration can be performed by nmap: The script telnet-ntlm-info.nse will obtain NTLM info (Windows versions). From the telnet RFC: In the TELNET Protocol are various "options" that will be sanctioned and may be used with the "DO, DON'T, WILL, WON'T" structure to allow a user and server to agree to use a more elaborate (or perhaps just different) set of conventions for their TELNET connection. Such options could include changing the character set, the echo mode, etc. I know

```bash
nc -vn  23
```

### analysis: **Banner Grabbing** (command 2)

All the interesting enumeration can be performed by nmap: The script telnet-ntlm-info.nse will obtain NTLM info (Windows versions). From the telnet RFC: In the TELNET Protocol are various "options" that will be sanctioned and may be used with the "DO, DON'T, WILL, WON'T" structure to allow a user and server to agree to use a more elaborate (or perhaps just different) set of conventions for their TELNET connection. Such options could include changing the character set, the echo mode, etc. I know

```bash
nmap -n -sV -Pn --script "*telnet* and safe" -p 23
```

### analysis: HackTricks Automatic Commands

Instantly available setup for vulnerability assessment & penetration testing. Run a full pentest from anywhere with 20+ tools & features that go from recon to reporting. We don't replace pentesters - we develop custom tools, detection & exploitation modules to give them back some time to dig deeper, pop shells, and have fun. {% embed url="https://pentest-tools.com/" %} Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want

Documented artifact:
Protocol_Name: Telnet    #Protocol Abbreviation if there is one.
Port_Number:  23     #Comma separated if there is more than one.
Protocol_Description: Telnet          #Protocol Abbreviation Spelled out

Entry_1:
  Name: Notes
  Description: Notes for t=Telnet
  Note: |
    wireshark to hear creds being passed
    tcp.port == 23 and ip.addr != myip

    https://book.hacktricks.xyz/pentesting/pentesting-telnet

Entry_2:
  Name: Banner Grab
  Description: Grab Telnet Banner
  Command: nc -vn {IP} 23

Entry_3:
  Name: Nmap with scripts
  Description: Run nmap scripts for telnet
  Command: nmap -n -sV -Pn --script "*telnet*" -p 23 {IP}
  
Entry_4:
  Name: consoleless mfs enumeration
  Description: Telnet enumeration without the need to run msfconsole
  Note: sourced from https://github.com/carlospolop/legion
  Command: msfconsole -q -x 'use auxiliary/scanner/telnet/telnet_version; set RHOSTS {IP}; set RPORT 23; run; exit' && msfconsole -q -x 'use auxiliary/scanner/tel

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-telnet.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-telnet.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
