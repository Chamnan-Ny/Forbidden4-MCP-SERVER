# Port scan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3FB38AF2CAFDB18F`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Fluffy/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Fluffy/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** CTF 11
**Difficulty:** 

## Description

During this range, I realized that my certipy-ad version was too low, which caused some inaccurate problems when scanning and collecting information. However, I haven't updated this system for a long time, and then a problem occurred that the public key verification of sudo apt update failed. If you also have this problem, please refer to the official link: In addition, we must always remember that in a domain environment, the time zone of the local machine should always be kept consistent with the time zone of the domain control server. Otherwise, we will not be able to obtain the TGT ticket normally, and naturally we will not be able to obtain the correct bloodhound results. sudo ntpdate dc01.fluffy.htb

## Concept

During this range, I realized that my certipy-ad version was too low, which caused some inaccurate problems when scanning and collecting information. However, I haven't updated this system for a long time, and then a problem occurred that the public key verification of sudo apt update failed. If you also have this problem, please refer to the official link: In addition, we must always remember that in a domain environment, the time zone of the local machine should always be kept consistent with the time zone of the domain control server. Otherwise, we will not be able to obtain the TGT ticket normally, and naturally we will not be able to obtain the correct bloodhound results. sudo ntpdate dc01.fluffy.htb

## Objective

Reproduce the documented solution for Port scan and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Port 445 SMB

## Tools

nmap, python, file, john, smbclient, bloodhound, responder, evil-winrm

## Phases

### analysis: Port 445 SMB

I would prefer to start with smb service because we have known the credit Let's check it by smbmap and smbclient Let's enumerate them manually Let's check what information from this pdf. There are a few vulners here and we can check them one by one. The most interesting one is CVE-2025-24071 CVE-2025-24071: NTLM Hash Leak via RAR/ZIP Extraction and .library-ms File Resources There are poc links And think about this line from smbmap: IT READ, WRITE That means we can upload files into this directo

Documented artifact:
┌──(wither㉿localhost)-[~/Templates/htb-labs/Fluffy]
└─$ smbclient  //{target_ip}/IT -U j.fleischman
Password for [WORKGROUP\j.fleischman]:
Try "help" to get a list of possible commands.
smb: \> ls
  .                                   D        0  Sat Jul 12 03:16:54 2025
  ..                                  D        0  Sat Jul 12 03:16:54 2025
  Everything-1.4.1.1026.x64           D        0  Sat Apr 19 01:08:44 2025
  Everything-1.4.1.1026.x64.zip       A  1827464  Sat Apr 19 01:04:05 2025
  KeePass-2.58                        D        0  Sat Apr 19 01:08:38 2025
  KeePass-2.58.zip                    A  3225346  Sat Apr 19 01:03:17 2025
  Upgrade_Notice.pdf                  A   169963  Sun May 18 00:31:07 2025

                5842943 blocks of size 4096. 2224986 blocks available
smb: \> download Upgrade_Notice.pdf
download: command not found
smb: \> get Upgrade_Notice.pdf
getting file \Upgrade_Notice.pdf of size 169963 as Upgrade_Notice.pdf (26.9 KiloBytes/sec

**Expected:** Machine Information

As is common in real life Windows pentests, you will start the Fluffy box with credentials for the following account: j.fleischman / J0elTHEM4n1990!
...
┌──(wither㉿localhost)-[~/Templates/htb-labs/Fluffy]
└─$ smbmap -H {target_ip} -u 'j.fleischman' -p 'J0elTHEM4n1990!'

    ________  ___      ___  _______   ___      ___       __         _______
   /"       )|"  \    /"  ||   _  "\ |"  \    /"  |     /""\       |   __ "\
  (:   \___/  \   \  //   |(. |_)  :) \   \  //   |    /    \      (. |__) :)
   \___  \    /\  \/.    ||:     \/   /\   \/.    |   /' /\  \     |:  ____/
    __/  \   |: \.        |(|  _  \  |: \.        |  //  __'  \    (|  /
   /" \   :) |.  \    /:  ||: |_)  :)|.  \    /:  | /   /  \   \  /|__/ \
  (_______/  |___|\__/|___|(_______/ |___|\__/|___|(___/    \___)(_______)
-----------------------------------------------------------------------------
SMBMap - Samba Share Enumerator v1.10.7 | Shawn Evans - ShawnDEvans@gmail.com
                     https://github.com/ShawnDEvans/smbmap

[*] Detected 1 hosts serving SMB                                                                                                  
[*] E
...
https://github.com/0x

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Fluffy/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Fluffy/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
