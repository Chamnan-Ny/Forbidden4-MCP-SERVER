# Network Services

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6A3AD385EBAA8C9C`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Network Services.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Network%20Services.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

What is SMB? SMB - Server Message Block Protocol - is a client-server communication protocol used for sharing access to files, printers, serial ports and other resources on a network. [source] Servers make file systems and other resources (printers, named pipes, APIs) available to clients on the network. Client computers may have their own hard disks, but they also want access to the shared file systems and printers on the servers. The SMB protocol is known as a response-request protocol, meaning that it transmits multiple messages between the client and server to establish a connection. Clients connect to servers using TCP/IP (actually NetBIOS over TCP/IP as specified in RFC1001 and RFC1002

## Concept

What is SMB? SMB - Server Message Block Protocol - is a client-server communication protocol used for sharing access to files, printers, serial ports and other resources on a network. [source] Servers make file systems and other resources (printers, named pipes, APIs) available to clients on the network. Client computers may have their own hard disks, but they also want access to the shared file systems and printers on the servers. The SMB protocol is known as a response-request protocol, meaning that it transmits multiple messages between the client and server to establish a connection. Clients connect to servers using TCP/IP (actually NetBIOS over TCP/IP as specified in RFC1001 and RFC1002

## Objective

Reproduce the documented solution for Network Services and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumerating SMB
- Enumerating SMB (command 2)
- Exploiting SMB
- Exploiting SMB (command 2)

## Tools

nmap, netcat, file, tcpdump, john, hydra, smbclient

## Phases

### enumeration: Enumerating SMB

Lets Get Started Before we begin, make sure to deploy the room and give it some time to boot. Please be aware, this can take up to five minutes so be patient! Enumeration Enumeration is the process of gathering information on a target in order to find potential attack vectors and aid in exploitation. This process is essential for an attack to be successful, as wasting time with exploits that either don't work or can crash the system can be a waste of energy. Enumeration can be used to gather use

Documented artifact:
rustscan -a {target_ip} --ulimit 5000 -b 65535 -- -A

### enumeration: Enumerating SMB (command 2)

Lets Get Started Before we begin, make sure to deploy the room and give it some time to boot. Please be aware, this can take up to five minutes so be patient! Enumeration Enumeration is the process of gathering information on a target in order to find potential attack vectors and aid in exploitation. This process is essential for an attack to be successful, as wasting time with exploits that either don't work or can crash the system can be a waste of energy. Enumeration can be used to gather use

Documented artifact:
enum4linux -g {target_ip}

### exploitation: Exploiting SMB

Types of SMB Exploit While there are vulnerabilities such as CVE-2017-7494 that can allow remote code execution by exploiting SMB, you're more likely to encounter a situation where the best way into a system is due to misconfigurations in the system. In this case, we're going to be exploiting anonymous SMB share access- a common misconfiguration that can allow us to gain information that will lead to a shell. Method Breakdown So, from our enumeration stage, we know: The SMB share location The na

Documented artifact:
Does the share allow anonymous access? Y/N? *Y*

*use help to see the commands for smb then use more "Working from home lala.txt"*

Great! Have a look around for any interesting documents that could contain valuable information. Who can we assume this profile folder belongs to? *John Cactus*

What service has been configured to allow him to work from home? *ssh*

Okay! Now we know this, what directory on the share should we look in? *.ssh*

This directory contains authentication keys that allow a user to authenticate themselves on, and then access, a server. Which of these keys is most useful to us?
*id_rsa*

Download this file to your local machine, and change the permissions to "600" using "chmod 600 [file]".
Now, use the information you have already gathered to work out the username of the account. Then, use the service and key to log-in to the server.
What is the smb.txt flag? *<REDACTED_FLAG>*

**Expected:** What is the name of the file in the anonymous FTP directory? *PUBLIC_NOTICE.txt*

What do we think a possible username could be? *Mike*

Great! Now we've got details about the FTP server and, crucially, a possible username. Let's see what we can do with that... *No answer needed*

###  Exploiting FTP 

Types of FTP Exploit

Similarly to Telnet, when using FTP both the command and data channels are unencrypted. Any data sent over these channels can be intercepted and read.

With data from FTP being sent in plaintext, if a man-in-the-middle attack took place an attacker could reveal anything sent through this protocol (such as passwords). An article written by JSCape demonstrates and explains this process using ARP-Poisoning to trick a victim into sending sensitive information to an attacker, rather than a legitimate source.

When looking at an FTP server from the position we find ourselves in for this machine, an
...
What is the password for the user "mike"? *password*

Bingo! Now, let's connect to the FTP server as this user using "ftp [IP]" and entering the credentials when prompted  *No answer needed*
...

### exploitation: Exploiting SMB (command 2)

Types of SMB Exploit While there are vulnerabilities such as CVE-2017-7494 that can allow remote code execution by exploiting SMB, you're more likely to encounter a situation where the best way into a system is due to misconfigurations in the system. In this case, we're going to be exploiting anonymous SMB share access- a common misconfiguration that can allow us to gain information that will lead to a shell. Method Breakdown So, from our enumeration stage, we know: The SMB share location The na

**Expected:** What is the name of the file in the anonymous FTP directory? *PUBLIC_NOTICE.txt*

What do we think a possible username could be? *Mike*

Great! Now we've got details about the FTP server and, crucially, a possible username. Let's see what we can do with that... *No answer needed*

###  Exploiting FTP 

Types of FTP Exploit

Similarly to Telnet, when using FTP both the command and data channels are unencrypted. Any data sent over these channels can be intercepted and read.

With data from FTP being sent in plaintext, if a man-in-the-middle attack took place an attacker could reveal anything sent through this protocol (such as passwords). An article written by JSCape demonstrates and explains this process using ARP-Poisoning to trick a victim into sending sensitive information to an attacker, rather than a legitimate source.

When looking at an FTP server from the position we find ourselves in for this machine, an
...
What is the password for the user "mike"? *password*

Bingo! Now, let's connect to the FTP server as this user using "ftp [IP]" and entering the credentials when prompted  *No answer needed*
...

### exploitation: Exploiting SMB (command 3)

Types of SMB Exploit While there are vulnerabilities such as CVE-2017-7494 that can allow remote code execution by exploiting SMB, you're more likely to encounter a situation where the best way into a system is due to misconfigurations in the system. In this case, we're going to be exploiting anonymous SMB share access- a common misconfiguration that can allow us to gain information that will lead to a shell. Method Breakdown So, from our enumeration stage, we know: The SMB share location The na

**Expected:** What is the name of the file in the anonymous FTP directory? *PUBLIC_NOTICE.txt*

What do we think a possible username could be? *Mike*

Great! Now we've got details about the FTP server and, crucially, a possible username. Let's see what we can do with that... *No answer needed*

###  Exploiting FTP 

Types of FTP Exploit

Similarly to Telnet, when using FTP both the command and data channels are unencrypted. Any data sent over these channels can be intercepted and read.

With data from FTP being sent in plaintext, if a man-in-the-middle attack took place an attacker could reveal anything sent through this protocol (such as passwords). An article written by JSCape demonstrates and explains this process using ARP-Poisoning to trick a victim into sending sensitive information to an attacker, rather than a legitimate source.

When looking at an FTP server from the position we find ourselves in for this machine, an
...
What is the password for the user "mike"? *password*

Bingo! Now, let's connect to the FTP server as this user using "ftp [IP]" and entering the credentials when prompted  *No answer needed*
...

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Network Services.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Network%20Services.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
