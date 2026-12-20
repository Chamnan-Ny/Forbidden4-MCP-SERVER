# 139,445 - Pentesting SMB

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-795F0F95A1A6DD3C`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-smb/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-smb/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

The _Network Basic Input Output System_ (NetBIOS) is a software protocol designed to enable applications, PCs, and Desktops within a local area network (LAN) to interact with network hardware and facilitate the transmission of data across the network. The identification and location of software applications operating on a NetBIOS network are achieved through their NetBIOS names, which can be up to 16 characters in length and are often distinct from the computer name. A NetBIOS session between two applications is initiated when one application (acting as the client) issues a command to "call" another application (acting as the server) utilizing TCP Port 139.

## Concept

The _Network Basic Input Output System_ (NetBIOS) is a software protocol designed to enable applications, PCs, and Desktops within a local area network (LAN) to interact with network hardware and facilitate the transmission of data across the network. The identification and location of software applications operating on a NetBIOS network are achieved through their NetBIOS names, which can be up to 16 characters in length and are often distinct from the computer name. A NetBIOS session between two applications is initiated when one application (acting as the client) issues a command to "call" another application (acting as the server) utilizing TCP Port 139.

## Objective

Reproduce the documented solution for 139,445 - Pentesting SMB and recover the flag.

## Prerequisites

- Install: apt-get install crackmapexec

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Port 139
- Port 445
- IPC$ Share
- SMB server version

## Tools

nmap, python, file, tcpdump, hashcat, hydra, smbclient, crackmapexec, impacket, responder

## Phases

### analysis: **Port 139**

The _Network Basic Input Output System_ (NetBIOS) is a software protocol designed to enable applications, PCs, and Desktops within a local area network (LAN) to interact with network hardware and facilitate the transmission of data across the network. The identification and location of software applications operating on a NetBIOS network are achieved through their NetBIOS names, which can be up to 16 characters in length and are often distinct from the computer name. A NetBIOS session between tw

**Expected:** 139/tcp   open  netbios-ssn   Microsoft Windows netbios-ssn

### analysis: Port 445

Technically, Port 139 is referred to as ‘NBT over IP’, whereas Port 445 is identified as ‘SMB over IP’. The acronym SMB stands for ‘Server Message Blocks’, which is also modernly known as the Common Internet File System (CIFS). As an application-layer network protocol, SMB/CIFS is primarily utilized to enable shared access to files, printers, serial ports, and facilitate various forms of communication between nodes on a network. For example, in the context of Windows, it is highlighted that SMB

**Expected:** 445/tcp   open  microsoft-ds  Windows 7 Professional 7601 Service Pack 1 microsoft-ds (workgroup: WORKGROUP)

### analysis: IPC$ Share

Access to the IPC$ share can be obtained through an anonymous null session, allowing for interaction with services exposed via named pipes. The utility enum4linux is useful for this purpose. Utilized properly, it enables the acquisition of: Information on the operating system Details on the parent domain A compilation of local users and groups Information on available SMB shares The effective system security policy This functionality is critical for network administrators and security profession

```bash
enum4linux -a target_ip
```

### analysis: SMB server version

To look for possible exploits to the SMB version it important to know which version is being used. If this information does not appear in other used tools, you can: Use the MSF auxiliary module \_auxiliary/scanner/smb/smb\_version Or this script:

```bash
#!/bin/sh
#Author: rewardone
#Description:
# Requires root or enough permissions to use tcpdump
# Will listen for the first 7 packets of a null login
# and grab the SMB Version
#Notes:
# Will sometimes not capture or will print multiple
# lines. May need to run a second time for success.
if [ -z $1 ]; then echo "Usage: ./smbver.sh RHOST {RPORT}" && exit; else rhost=$1; fi
if [ ! -z $2 ]; then rport=$2; else rport=139; fi
tcpdump -s0 -n -i tap0 src $rhost and port $rport -A -c 7 2>/dev/null | grep -i "samba\|s.a.m" | tr -d '.' | grep -oP 'UnixSamba.*[0-9a-z]' | tr -d '\n' & echo -n "$rhost: " &
echo "exit" | smbclient -L $rhost 1>/dev/null 2>/dev/null
echo "" && sleep .1
```

### enumeration: Enumerate Users, Groups & Logged On Users

This info should already being gathered from enum4linux and enum4linux-ng

```bash
crackmapexec smb {target_ip} --users [-u  -p ]
crackmapexec smb {target_ip} --groups [-u  -p ]
crackmapexec smb {target_ip} --groups --loggedon-users [-u  -p ]

ldapsearch -x -b "DC=DOMAIN_NAME,DC=LOCAL" -s sub "(&(objectclass=user))" -h {target_ip} | grep -i samaccountname: | cut -f 2 -d " "

rpcclient -U "" -N {target_ip}
enumdomusers
enumdomgroups
```

### enumeration: Enumerate local users

Impacket Oneliner

```bash
lookupsid.py -no-pass hostname.local
```

### enumeration: Enumerate local users (command 2)

Impacket Oneliner

```bash
for i in $(seq 500 1100);do rpcclient -N -U "" {target_ip} -c "queryuser 0x$(printf '%x\n' $i)" | grep "User Name\|user_rid\|group_rid" && echo "";done
```

### analysis: List shared folders

It is always recommended to look if you can access to anything, if you don't have credentials try using null credentials/guest user.

```bash
smbclient --no-pass -L // # Null user
smbclient -U 'username[%passwd]' -L [--pw-nt-hash] // #If you omit the pwd, it will be prompted. With --pw-nt-hash, the pwd provided is the NT hash

smbmap -H  [-P ] #Null user
smbmap -u "username" -p "password" -H  [-P ] #Creds
smbmap -u "username" -p ":" -H  [-P ] #Pass-the-Hash
smbmap -R -u "username" -p "password" -H  [-P ] #Recursive list

crackmapexec smb  -u '' -p '' --shares #Null user
crackmapexec smb  -u 'username' -p 'password' --shares #Guest user
crackmapexec smb  -u 'username' -H '' --shares #Guest user
```

### enumeration: **Manually enumerate windows shares and connect to them**

It may be possible that you are restricted to display any shares of the host machine and when you try to list them it appears as if there aren't any shares to connect to. Thus it might be worth a short to try to manually connect to a share. To enumerate the shares manually you might want to look for responses like NT\_STATUS\_ACCESS\_DENIED and NT\_STATUS\_BAD\_NETWORK\_NAME, when using a valid session (e.g. null session or valid credentials). These may indicate whether the share exists and you

```bash
smbclient -U '%' -N \\\\\\ # null session to connect to a windows share
smbclient -U '' \\\\\\ # authenticated session to connect to a windows share (you will be prompted for a password)
```

### enumeration: **Manually enumerate windows shares and connect to them** (command 2)

It may be possible that you are restricted to display any shares of the host machine and when you try to list them it appears as if there aren't any shares to connect to. Thus it might be worth a short to try to manually connect to a share. To enumerate the shares manually you might want to look for responses like NT\_STATUS\_ACCESS\_DENIED and NT\_STATUS\_BAD\_NETWORK\_NAME, when using a valid session (e.g. null session or valid credentials). These may indicate whether the share exists and you

```bash
#/bin/bash

ip=''
shares=('C$' 'D$' 'ADMIN$' 'IPC$' 'PRINT$' 'FAX$' 'SYSVOL' 'NETLOGON')

for share in ${shares[*]}; do
    output=$(smbclient -U '%' -N \\\\$ip\\$share -c '')

    if [[ -z $output ]]; then
        echo "[+] creating a null session is possible for $share" # no output if command goes through, thus assuming that a session was created
    else
        echo $output # echo error message (e.g. NT_STATUS_ACCESS_DENIED or NT_STATUS_BAD_NETWORK_NAME)
    fi
done
```

### enumeration: **Manually enumerate windows shares and connect to them** (command 3)

It may be possible that you are restricted to display any shares of the host machine and when you try to list them it appears as if there aren't any shares to connect to. Thus it might be worth a short to try to manually connect to a share. To enumerate the shares manually you might want to look for responses like NT\_STATUS\_ACCESS\_DENIED and NT\_STATUS\_BAD\_NETWORK\_NAME, when using a valid session (e.g. null session or valid credentials). These may indicate whether the share exists and you

```bash
smbclient -U '%' -N \\\\{target_ip}\\im_clearly_not_here # returns NT_STATUS_BAD_NETWORK_NAME
smbclient -U '%' -N \\\\{target_ip}\\ADMIN$ # returns NT_STATUS_ACCESS_DENIED or even gives you a session
```

### enumeration: **Enumerate shares from Windows / without third-party tools**

PowerShell CMD console MMC Snap-in (graphical) explorer.exe (graphical), enter \\\ to see the available non-hidden shares.

```bash
# Retrieves the SMB shares on the locale computer.
Get-SmbShare
Get-WmiObject -Class Win32_Share
# Retrieves the SMB shares on a remote computer.
get-smbshare -CimSession ""
# Retrieves the connections established from the local SMB client to the SMB servers.
Get-SmbConnection
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-smb/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-smb/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
