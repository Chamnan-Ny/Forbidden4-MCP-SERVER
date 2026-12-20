# Attacking Kerberos

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-523C764029CF54CF`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Attacking Kerberos.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Attacking%20Kerberos.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

﻿﻿﻿This room will cover all of the basics of attacking Kerberos the windows ticket-granting service; we'll cover the following: Initial enumeration using tools like Kerbrute and Rubeus Kerberoasting AS-REP Roasting with Rubeus and Impacket Golden/Silver Ticket Attacks Pass the Ticket Skeleton key attacks using mimikatz This room will be related to very real-world applications and will most likely not help with any CTFs however it will give you great starting knowledge of how to escalate your privileges to a domain admin by attacking Kerberos and allow you to take over and control a network. It is recommended to have knowledge of general post-exploitation, active directory basics, and windows command line to be successful with this room. What is Kerberos? - Kerberos is the default authentication service for Microsoft Windows domains. It is intended to be more "secure" than NTLM by using t

## Concept

﻿﻿﻿This room will cover all of the basics of attacking Kerberos the windows ticket-granting service; we'll cover the following: Initial enumeration using tools like Kerbrute and Rubeus Kerberoasting AS-REP Roasting with Rubeus and Impacket Golden/Silver Ticket Attacks Pass the Ticket Skeleton key attacks using mimikatz This room will be related to very real-world applications and will most likely not help with any CTFs however it will give you great starting knowledge of how to escalate your privileges to a domain admin by attacking Kerberos and allow you to take over and control a network. It is recommended to have knowledge of general post-exploitation, active directory basics, and windows command line to be successful with this room. What is Kerberos? - Kerberos is the default authentication service for Microsoft Windows domains. It is intended to be more "secure" than NTLM by using t

## Objective

Reproduce the documented solution for Attacking Kerberos and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration w/ Kerbrute
- Enumeration w/ Kerbrute (command 2)
- Enumeration w/ Kerbrute (command 3)
- Harvesting & Brute-Forcing Tickets w/ Rubeus

## Tools

python, file, hashcat, cyberchef, git, impacket, bloodhound

## Phases

### enumeration: Enumeration w/ Kerbrute

Kerbrute is a popular enumeration tool used to brute-force and enumerate valid active-directory users by abusing the Kerberos pre-authentication. For more information on enumeration using Kerbrute check out the Attacktive Directory room by Sq00ky - https://tryhackme.com/room/attacktivedirectory You need to add the DNS domain name along with the machine IP to /etc/hosts inside of your attacker machine or these attacks will not work for you - {target_ip} CONTROLLER.local Abusing Pre-Authenticatio

```bash
cat /etc/hosts
127.0.0.1       localhost
{target_ip}       kali
{target_ip}   magician
{target_ip}   git.git-and-crumpets.thm
{target_ip}    hipflasks.thm hipper.hipflasks.thm
{target_ip}     raz0rblack raz0rblack.thm
{target_ip}    lab.enterprise.thm
{target_ip}     source
{target_ip}    CONTROLLER.local
# The following lines are desirable for IPv6 capable hosts
::1     localhost ip6-localhost ip6-loopback
ff02::1 ip6-allnodes
ff02::2 ip6-allrouters
```

### enumeration: Enumeration w/ Kerbrute (command 2)

Kerbrute is a popular enumeration tool used to brute-force and enumerate valid active-directory users by abusing the Kerberos pre-authentication. For more information on enumeration using Kerbrute check out the Attacktive Directory room by Sq00ky - https://tryhackme.com/room/attacktivedirectory You need to add the DNS domain name along with the machine IP to /etc/hosts inside of your attacker machine or these attacks will not work for you - {target_ip} CONTROLLER.local Abusing Pre-Authenticatio

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_kerberos]
└─$ mv kerbrute_linux_amd64 kerbrute         
                                                                                   
┌──(kali㉿kali)-[~/Downloads/learning_kerberos]
└─$ ls
kerbrute  User.txt
                                                                                   
┌──(kali㉿kali)-[~/Downloads/learning_kerberos]
└─$ chmod +x kerbrute

### enumeration: Enumeration w/ Kerbrute (command 3)

Kerbrute is a popular enumeration tool used to brute-force and enumerate valid active-directory users by abusing the Kerberos pre-authentication. For more information on enumeration using Kerbrute check out the Attacktive Directory room by Sq00ky - https://tryhackme.com/room/attacktivedirectory You need to add the DNS domain name along with the machine IP to /etc/hosts inside of your attacker machine or these attacks will not work for you - {target_ip} CONTROLLER.local Abusing Pre-Authenticatio

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_kerberos]
└─$ ./kerbrute userenum --dc CONTROLLER.local -d CONTROLLER.local User.txt

    __             __               __     
   / /_____  _____/ /_  _______  __/ /____ 
  / //_/ _ \/ ___/ __ \/ ___/ / / / __/ _ \
 / ,  Using KDC(s):
2022/08/20 13:15:16 >   CONTROLLER.local:88

2022/08/20 13:15:17 >  [+] VALID USERNAME:       admin1@CONTROLLER.local
2022/08/20 13:15:17 >  [+] VALID USERNAME:       administrator@CONTROLLER.local
2022/08/20 13:15:17 >  [+] VALID USERNAME:       admin2@CONTROLLER.local
2022/08/20 13:15:18 >  [+] VALID USERNAME:       machine1@CONTROLLER.local
2022/08/20 13:15:18 >  [+] VALID USERNAME:       user1@CONTROLLER.local
2022/08/20 13:15:18 >  [+] VALID USERNAME:       sqlservice@CONTROLLER.local
2022/08/20 13:15:18 >  [+] VALID USERNAME:       user2@CONTROLLER.local
2022/08/20 13:15:18 >  [+] VALID USERNAME:       user3@CONTROLLER.local
2022/08/20 13:15:18 >  [+] VALID USERNAME:       machine2@CONTRO

### analysis: Harvesting & Brute-Forcing Tickets w/ Rubeus

To start this task you will need to RDP or SSH into the machine your credentials are Your Machine IP is {target_ip} Rubeus is a powerful tool for attacking Kerberos. Rubeus is an adaptation of the kekeo tool and developed by HarmJ0y the very well known active directory guru. Rubeus has a wide variety of attacks and features that allow it to be a very versatile tool for attacking Kerberos. Just some of the many tools and attacks include overpass the hash, ticket requests and renewals, ticket man

**Expected:** Username: Administrator 
Password: <REDACTED_SECRET>
Domain: controller.local
...
xfreerdp /u:Administrator /p:'P@$$W0rd' /v:{target_ip} /size:90%
...
What is the HTTPService Password? *Summer2020*
...
*ntlm*
...
What is the SQLService NTLM Hash? *cd40c9ed96265531b21fc5b1dafcfb0a*
...
What is the Administrator NTLM Hash? *2777b7fec870e04dda00cd7260f7bee6*

*creating a silver ticket*
...
[kerberos-ticket](https://www.ired.team/offensive-security-experiments/active-directory-kerberos-abuse/kerberos-silver-tickets)

### Kerberos Backdoors w/ mimikatz 

Along with maintaining access using golden and silver tickets mimikatz has one other trick up its sleeves when it comes to attacking Kerberos. Unlike the golden and silver ticket attacks a Kerberos backdoor is much more subtle because it acts similar to a rootkit by implanting itself into the memory of the domain forest allowing itself access to any of the machines with a master password. 

The Kerberos backdoor works by implanting a skeleton key that abuses the way that the AS-REQ validates encrypted timestamps. A skeleton key only works using Kerberos RC4 encryption. 

The default hash for a mimikatz skeleton key is 60BA4FCADC466C7A03

### analysis: Harvesting & Brute-Forcing Tickets w/ Rubeus (command 2)

To start this task you will need to RDP or SSH into the machine your credentials are Your Machine IP is {target_ip} Rubeus is a powerful tool for attacking Kerberos. Rubeus is an adaptation of the kekeo tool and developed by HarmJ0y the very well known active directory guru. Rubeus has a wide variety of attacks and features that allow it to be a very versatile tool for attacking Kerberos. Just some of the many tools and attacks include overpass the hash, ticket requests and renewals, ticket man

**Expected:** Username: Administrator 
Password: <REDACTED_SECRET>
Domain: controller.local
...
xfreerdp /u:Administrator /p:'P@$$W0rd' /v:{target_ip} /size:90%
...
What is the HTTPService Password? *Summer2020*
...
*ntlm*
...
What is the SQLService NTLM Hash? *cd40c9ed96265531b21fc5b1dafcfb0a*
...
What is the Administrator NTLM Hash? *2777b7fec870e04dda00cd7260f7bee6*

*creating a silver ticket*
...
[kerberos-ticket](https://www.ired.team/offensive-security-experiments/active-directory-kerberos-abuse/kerberos-silver-tickets)

### Kerberos Backdoors w/ mimikatz 

Along with maintaining access using golden and silver tickets mimikatz has one other trick up its sleeves when it comes to attacking Kerberos. Unlike the golden and silver ticket attacks a Kerberos backdoor is much more subtle because it acts similar to a rootkit by implanting itself into the memory of the domain forest allowing itself access to any of the machines with a master password. 

The Kerberos backdoor works by implanting a skeleton key that abuses the way that the AS-REQ validates encrypted timestamps. A skeleton key only works using Kerberos RC4 encryption. 

The default hash for a mimikatz skeleton key is 60BA4FCADC466C7A03

### analysis: Harvesting & Brute-Forcing Tickets w/ Rubeus (command 3)

To start this task you will need to RDP or SSH into the machine your credentials are Your Machine IP is {target_ip} Rubeus is a powerful tool for attacking Kerberos. Rubeus is an adaptation of the kekeo tool and developed by HarmJ0y the very well known active directory guru. Rubeus has a wide variety of attacks and features that allow it to be a very versatile tool for attacking Kerberos. Just some of the many tools and attacks include overpass the hash, ticket requests and renewals, ticket man

**Expected:** Username: Administrator 
Password: <REDACTED_SECRET>
Domain: controller.local
...
xfreerdp /u:Administrator /p:'P@$$W0rd' /v:{target_ip} /size:90%
...
What is the HTTPService Password? *Summer2020*
...
*ntlm*
...
What is the SQLService NTLM Hash? *cd40c9ed96265531b21fc5b1dafcfb0a*
...
What is the Administrator NTLM Hash? *2777b7fec870e04dda00cd7260f7bee6*

*creating a silver ticket*
...
[kerberos-ticket](https://www.ired.team/offensive-security-experiments/active-directory-kerberos-abuse/kerberos-silver-tickets)

### Kerberos Backdoors w/ mimikatz 

Along with maintaining access using golden and silver tickets mimikatz has one other trick up its sleeves when it comes to attacking Kerberos. Unlike the golden and silver ticket attacks a Kerberos backdoor is much more subtle because it acts similar to a rootkit by implanting itself into the memory of the domain forest allowing itself access to any of the machines with a master password. 

The Kerberos backdoor works by implanting a skeleton key that abuses the way that the AS-REQ validates encrypted timestamps. A skeleton key only works using Kerberos RC4 encryption. 

The default hash for a mimikatz skeleton key is 60BA4FCADC466C7A03

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Attacking Kerberos.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Attacking%20Kerberos.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
