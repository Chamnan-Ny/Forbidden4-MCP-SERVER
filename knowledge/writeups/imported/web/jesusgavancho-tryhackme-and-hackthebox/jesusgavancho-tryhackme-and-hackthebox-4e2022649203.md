# Nmap Basic Port Scans

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E127DA53571DC90`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Nmap Basic Port Scans.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Nmap%20Basic%20Port%20Scans.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

This room is the second in the Nmap series (part of the Introduction to Network Security module). Nmap Live Host Discovery Nmap Basic Port Scans Nmap Advanced Port Scans Nmap Post Port Scans In the previous room, we focused on discovering online systems. So far, we have covered three steps of a Nmap scan: Enumerate targets Discover live hosts Reverse-DNS lookup The next step would be checking which ports are open and listening and which ports are closed. Therefore, in this room and the next one, we focus on port scanning and the different types of port scans used by nmap. This room explains: TCP connect port scan TCP SYN port scan UDP port scan Moreover, we discuss the different options to s

## Concept

This room is the second in the Nmap series (part of the Introduction to Network Security module). Nmap Live Host Discovery Nmap Basic Port Scans Nmap Advanced Port Scans Nmap Post Port Scans In the previous room, we focused on discovering online systems. So far, we have covered three steps of a Nmap scan: Enumerate targets Discover live hosts Reverse-DNS lookup The next step would be checking which ports are open and listening and which ports are closed. Therefore, in this room and the next one, we focus on port scanning and the different types of port scans used by nmap. This room explains: TCP connect port scan TCP SYN port scan UDP port scan Moreover, we discuss the different options to s

## Objective

Reproduce the documented solution for Nmap Basic Port Scans and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TCP Connect Scan
- TCP SYN Scan
- UDP Scan

## Tools

nmap, wireshark

## Phases

### recon: TCP Connect Scan

TCP connect scan works by completing the TCP 3-way handshake. In standard TCP connection establishment, the client sends a TCP packet with SYN flag set, and the server responds with SYN/ACK if the port is open; finally, the client completes the 3-way handshake by sending an ACK. We are interested in learning whether the TCP port is open, not establishing a TCP connection. Hence the connection is torn as soon as its state is confirmed by sending a RST/ACK. You can choose to run TCP connect scan u

**Expected:** ┌──(kali㉿kali)-[~]
└─$ nmap -sT {target_ip}                  
Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-29 19:17 EDT
Nmap scan report for {target_ip}
Host is up (0.19s latency).
Not shown: 994 closed tcp ports (conn-refused)
PORT    STATE SERVICE
22/tcp  open  ssh
25/tcp  open  smtp
80/tcp  open  http
110/tcp open  pop3
111/tcp open  rpcbind
143/tcp open  imap

Nmap done: 1 IP address (1 host up) scanned in 18.28 seconds

### recon: TCP SYN Scan

Unprivileged users are limited to connect scan. However, the default scan mode is SYN scan, and it requires a privileged (root or sudoer) user to run it. SYN scan does not need to complete the TCP 3-way handshake; instead, it tears down the connection once it receives a response from the server. Because we didn’t establish a TCP connection, this decreases the chances of the scan being logged. We can select this scan type by using the -sS option. The figure below shows how the TCP SYN scan works

**Expected:** ┌──(kali㉿kali)-[~]
└─$ sudo nmap -sS {target_ip}
Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-29 19:31 EDT
Nmap scan report for {target_ip}
Host is up (0.19s latency).
Not shown: 993 closed tcp ports (reset)
PORT     STATE SERVICE
22/tcp   open  ssh
25/tcp   open  smtp
80/tcp   open  http
110/tcp  open  pop3
111/tcp  open  rpcbind
143/tcp  open  imap
6667/tcp open  irc

Nmap done: 1 IP address (1 host up) scanned in 2.79 seconds

### recon: UDP Scan

UDP is a connectionless protocol, and hence it does not require any handshake for connection establishment. We cannot guarantee that a service listening on a UDP port would respond to our packets. However, if a UDP packet is sent to a closed port, an ICMP port unreachable error (type 3, code 3) is returned. You can select UDP scan using the -sU option; moreover, you can combine it with another TCP scan. The following figure shows that if we send a UDP packet to an open UDP port, we cannot expect

Documented artifact:
──(kali㉿kali)-[~]
└─$ nmap -sU -F -v {target_ip}
You requested a scan type which requires root privileges.
QUITTING!
                                                                          
┌──(kali㉿kali)-[~]
└─$ sudo nmap -sU {target_ip} 
Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-29 19:38 EDT

                                                                          
┌──(kali㉿kali)-[~]
└─$ sudo nmap -sU -F -v {target_ip}
Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-29 19:39 EDT
Initiating Ping Scan at 19:39
Scanning {target_ip} [4 ports]
Completed Ping Scan at 19:39, 0.24s elapsed (1 total hosts)
Initiating Parallel DNS resolution of 1 host. at 19:39
Completed Parallel DNS resolution of 1 host. at 19:39, 0.02s elapsed
Initiating UDP Scan at 19:39
Scanning {target_ip} [100 ports]
Discovered open port 111/udp on {target_ip}
Increasing send delay for {target_ip} from 0 to 50 due to max_successful_tryno increase to 4
Increasing send delay for {targe

**Expected:** returned.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Nmap Basic Port Scans.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Nmap%20Basic%20Port%20Scans.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
