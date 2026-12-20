# 194,6667,6660-7000 - Pentesting IRC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6BF571843BF8251C`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-irc.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-irc.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

WhiteIntel is a dark-web fueled search engine that offers free functionalities to check if a company or its customers have been compromised by stealer malwares. Their primary goal of WhiteIntel is to combat account takeovers and ransomware attacks resulting from information-stealing malware. You can check their website and try their engine for free at: {% embed url="https://whiteintel.io" %}

## Concept

WhiteIntel is a dark-web fueled search engine that offers free functionalities to check if a company or its customers have been compromised by stealer malwares. Their primary goal of WhiteIntel is to combat account takeovers and ransomware attacks resulting from information-stealing malware. You can check their website and try their engine for free at: {% embed url="https://whiteintel.io" %}

## Objective

Reproduce the documented solution for 194,6667,6660-7000 - Pentesting IRC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Banner
- Manual
- Manual (command 2)

## Tools

nmap, netcat, openssl, whois

## Phases

### analysis: Basic Information

IRC, initially a plain text protocol, was assigned 194/TCP by IANA but is commonly run on 6667/TCP and similar ports to avoid needing root privileges for operation. A nickname is all that's needed to connect to a server. Following connection, the server performs a reverse-DNS lookup on the user's IP. Users are divided into operators, who need a username and password for more access, and regular users. Operators have varying levels of privileges, with administrators at the top. Default ports: 194

**Expected:** PORT     STATE SERVICE
6667/tcp open  irc

### analysis: Banner

IRC can support TLS.

```bash
nc -vn  
openssl s_client -connect : -quiet
```

### analysis: Manual

Here you can see how to connect and access the IRC using some random nickname and then enumerate some interesting info. You can learn more commands of IRC here. You can, also, atttempt to login to the server with a password. The default password for ngIRCd is wealllikedebian.

```bash
#Connection with random nickname
USER ran213eqdw123 0 * ran213eqdw123
NICK ran213eqdw123
#If a PING : is responded you need to send
#PONG :

VERSION
HELP
INFO
LINKS
HELPOP USERCMDS
HELPOP OPERCMDS
OPERATOR CAPA
ADMIN      #Admin info
USERS      #Current number of users
TIME       #Server's time
STATS a    #Only operators should be able to run this
NAMES      #List channel names and usernames inside of each channel -> Nombre del canal y nombre de las personas que estan dentro
LIST       #List channel names along with channel banner
WHOIS       #WHOIS a username
USERHOST    #If available, get hostname of a user
USERIP      #If available, get ip of a user
JOIN    #Connect to a channel

#Operator creds Brute-Force
OPER
```

### analysis: Manual (command 2)

Here you can see how to connect and access the IRC using some random nickname and then enumerate some interesting info. You can learn more commands of IRC here. You can, also, atttempt to login to the server with a password. The default password for ngIRCd is wealllikedebian.

```bash
PASS wealllikedebian
NICK patrick
USER test1 test2  :test3
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-irc.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-irc.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
