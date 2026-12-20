# Nmap Post Port Scans

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0CE2EBF60E6C8D24`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Nmap Post Port Scans.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Nmap%20Post%20Port%20Scans.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

This room is the last in the Nmap series (part of the Introduction to Network Security module). In this room, we focus on the steps that follow port-scanning: in particular, service detection, OS detection, Nmap scripting engine, and saving the scan results. Nmap Live Host Discovery Nmap Basic Port Scans Nmap Advanced Port Scans Nmap Post Port Scans In the first room of this series, we have learned how Nmap can enumerate targets, discover live hosts, and use reverse-DNS to find interesting names. The second and third rooms of the series focused on the basic and advanced types of scans for network ports. In the last room, as shown in the figure below, we focus on how Nmap can be used to: Dete

## Concept

This room is the last in the Nmap series (part of the Introduction to Network Security module). In this room, we focus on the steps that follow port-scanning: in particular, service detection, OS detection, Nmap scripting engine, and saving the scan results. Nmap Live Host Discovery Nmap Basic Port Scans Nmap Advanced Port Scans Nmap Post Port Scans In the first room of this series, we have learned how Nmap can enumerate targets, discover live hosts, and use reverse-DNS to find interesting names. The second and third rooms of the series focused on the basic and advanced types of scans for network ports. In the last room, as shown in the figure below, we focus on how Nmap can be used to: Dete

## Objective

Reproduce the documented solution for Nmap Post Port Scans and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Service Detection
- OS Detection and Traceroute
- Nmap Scripting Engine (NSE)
- Saving the Output

## Tools

nmap, file, foremost, git

## Phases

### analysis: Service Detection

Once Nmap discovers open ports, you can probe the available port to detect the running service. Further investigation of open ports is an essential piece of information as the pentester can use it to learn if there are any known vulnerabilities of the service. Join Vulnerabilities 101 to learn more about searching for vulnerable services. Adding -sV to your Nmap command will collect and determine service and version information for the open ports. You can control the intensity with --version-int

**Expected:** ┌──(kali㉿kali)-[~]
└─$ sudo nmap -sV --version-light {target_ip}
[sudo] password for kali: 
Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 19:18 EDT
Nmap scan report for {target_ip}
Host is up (0.19s latency).
Not shown: 994 closed tcp ports (reset)
PORT    STATE SERVICE VERSION
22/tcp  open  ssh     OpenSSH 6.7p1 Debian 5+deb8u8 (protocol 2.0)
25/tcp  open  smtp    Postfix smtpd
80/tcp  open  http    nginx 1.6.2
110/tcp open  pop3    Dovecot pop3d
111/tcp open  rpcbind
143/tcp open  imap    Dovecot imapd
Service Info: Host:  debra2.thm.local; OS: Linux; CPE: cpe:/o:linux:linux_kernel

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 9.61 seconds

### analysis: OS Detection and Traceroute

OS Detection Nmap can detect the Operating System (OS) based on its behaviour and any telltale signs in its responses. OS detection can be enabled using -O; this is an uppercase O as in OS. In this example, we ran nmap -sS -O {target_ip} on the AttackBox. Nmap detected the OS to be Linux 3.X, and then it guessed further that it was running kernel 3.13. Pentester Terminal pentester@TryHackMe$ sudo nmap -sS -O {target_ip} Starting Nmap 7.60 ( https://nmap.org ) at 2021-09-10 05:04 BST Nmap scan

**Expected:** ┌──(kali㉿kali)-[~]
└─$ sudo nmap -sS -O {target_ip}             
Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 19:29 EDT
Nmap scan report for {target_ip}
Host is up (0.18s latency).
Not shown: 994 closed tcp ports (reset)
PORT    STATE SERVICE
22/tcp  open  ssh
25/tcp  open  smtp
80/tcp  open  http
110/tcp open  pop3
111/tcp open  rpcbind
143/tcp open  imap
No exact OS matches for host (If you know what OS is running on it, see https://nmap.org/submit/ ).
TCP/IP fingerprint:
OS:SCAN(V=7.92%E=4%D=8/30%OT=22%CT=1%CU=39272%PV=Y%DS=2%DC=I%G=Y%TM=630E9D6
OS:7%P=x86_64-pc-linux-gnu)SEQ(SP=103%GCD=1%ISR=10A%TI=Z%CI=I%II=I%TS=8)SEQ
OS:(SP=103%GCD=1%ISR=10A%TI=Z%CI=I%TS=8)OPS(O1=M505ST11NW7%O2=M505ST11NW7%O
OS:3=M505NNT11NW7%O4=M505ST11NW7%O5=M505ST11NW7%O6=M505ST11)WIN(W1=68DF%W2=
OS:68DF%W3=68DF%W4=68DF%W5=68DF%W6=68DF)ECN(R=Y%DF=Y%T=40%W=6903%O=M505NNSN
OS:W7%CC=Y%Q=)T1(R=Y%DF=Y%T=40%S=O%A=S+%F=AS%RD=0%Q=)T2(R=N)T3(R=N)T4(R=Y%D
OS:F=Y%T=40%W=0%S=A%A=Z%F=R%O=%RD=0%Q=)T5(R=Y%DF=Y%T=4
...
┌──(kali㉿kali)-[~]
└─$ sudo nmap -sS --traceroute {target_ip}
Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 19:30 EDT
Nmap scan report for {target_ip}
Host is up (0.19s latency).
Not sh

### analysis: Nmap Scripting Engine (NSE)

A script is a piece of code that does not need to be compiled. In other words, it remains in its original human-readable form and does not need to be converted to machine language. Many programs provide additional functionality via scripts; moreover, scripts make it possible to add custom functionality that did not exist via the built-in commands. Similarly, Nmap provides support for scripts using the Lua language. A part of Nmap, Nmap Scripting Engine (NSE) is a Lua interpreter that allows Nmap

**Expected:** ┌──(kali㉿kali)-[/usr/share/nmap/scripts]
└─$ nano http-robots.txt.nse
...
http-vuln-cve2014-8877.nse
http-vuln-cve2015-1427.nse
http-vuln-cve2015-1635.nse
...
┌──(kali㉿kali)-[~]
└─$ sudo nmap -sS -sC {target_ip}          
[sudo] password for kali: 
Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 22:04 EDT
Nmap scan report for {target_ip}
Host is up (0.20s latency).
Not shown: 993 closed tcp ports (reset)
PORT    STATE SERVICE
22/tcp  open  ssh
| ssh-hostkey: 
|   1024 d5:80:97:a3:a8:3b:57:78:2f:0a:78:ae:ad:34:24:f4 (DSA)
|   2048 aa:66:7a:45:eb:d1:8c:00:e3:12:31:d8:76:8e:ed:3a (RSA)
|   256 3d:82:72:a3:07:49:2e:cb:d9:87:db:08:c6:90:56:65 (ECDSA)
|_  256 dc:f0:0c:89:70:87:65:ba:52:b1:e9:59:f7:5d:d2:6a (ED25519)
25/tcp  open  smtp
| ssl-cert: Subject: commonName=debra2.thm.local
| Not valid before: 2021-08-10T12:10:58
|_Not valid after:  2031-08-08T12:10:58
|_ssl-date: TLS randomness does not represent time
|_smtp-commands: debra2.thm.local, PIPELINING, SIZE 10240000, VRFY, ETRN, STARTTLS, ENHANCEDSTATUSCODES, 8BITMIME, DSN
53/tcp  open  domain
| dns-nsid: 
|_  bind.version: 9.9.5-9+deb8u19-Debian
80/tcp  open  http
|_http-title: Welcome
...
┌──(kali㉿kali)-[/usr/share/nmap/scri

### analysis: Saving the Output

Whenever you run a Nmap scan, it is only reasonable to save the results in a file. Selecting and adopting a good naming convention for your filenames is also crucial. The number of files can quickly grow and hinder your ability to find a previous scan result. The three main formats are: Normal Grepable (grepable) XML There is a fourth one that we cannot recommend: Script Kiddie Normal As the name implies, the normal format is similar to the output you get on the screen when scanning a target. Yo

Documented artifact:
pentester@TryHackMe$ cat 10.10.90.55_scan.gnmap 
# Nmap 7.60 scan initiated Fri Sep 10 05:14:19 2021 as: nmap -sS -sV -O -oG 10.10.90.55_scan MACHINE_IP
Host: {target_ip}	Status: Up
Host: MACHINE_IP	Ports: 22/open/tcp//ssh//OpenSSH 6.7p1 Debian 5+deb8u8 (protocol 2.0)/, 25/open/tcp//smtp//Postfix smtpd/, 80/open/tcp//http//nginx 1.6.2/, 110/open/tcp//pop3//Dovecot pop3d/, 111/open/tcp//rpcbind//2-4 (RPC #100000)/, 143/open/tcp//imap//Dovecot imapd/	Ignored State: closed (994)	OS: Linux 3.13	Seq Index: 257	IP ID Seq: All zeros
# Nmap done at Fri Sep 10 05:14:28 2021 -- 1 IP address (1 host up) scanned in 9.99 seconds

**Expected:** pentester@TryHackMe$ cat 10.10.90.55_scan.nmap 
# Nmap 7.60 scan initiated Fri Sep 10 05:14:19 2021 as: nmap -sS -sV -O -oN 10.10.90.55_scan MACHINE_IP
Nmap scan report for {target_ip}
Host is up (0.00086s latency).
Not shown: 994 closed ports
PORT    STATE SERVICE VERSION
22/tcp  open  ssh     OpenSSH 6.7p1 Debian 5+deb8u8 (protocol 2.0)
25/tcp  open  smtp    Postfix smtpd
80/tcp  open  http    nginx 1.6.2
110/tcp open  pop3    Dovecot pop3d
111/tcp open  rpcbind 2-4 (RPC #100000)
143/tcp open  imap    Dovecot imapd
MAC Address: 02:A0:E7:B5:B6:C5 (Unknown)
Device type: general purpose
Running: Linux 3.X
OS CPE: cpe:/o:linux:linux_kernel:3.13
OS details: Linux 3.13
Network Distance: 1 hop
Service Info: Host:  debra2.thm.local; OS: Linux; CPE: cpe:/o:linux:linux_kernel

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
# Nmap done at Fri Sep 10 05:14:28 2021 -- 1 IP address (1 host up) scanned in 9.99 seconds
...
┌──(kali㉿kali)-[~/Downloads/learning_nmap]
└─$ sudo nmap -sS --script "ssh2-enum-algos" {target_ip} -oN NormalMode
Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 22:17 EDT
Nmap scan report for {target_ip}
Host is up

### analysis: Saving the Output (command 2)

Whenever you run a Nmap scan, it is only reasonable to save the results in a file. Selecting and adopting a good naming convention for your filenames is also crucial. The number of files can quickly grow and hinder your ability to find a previous scan result. The three main formats are: Normal Grepable (grepable) XML There is a fourth one that we cannot recommend: Script Kiddie Normal As the name implies, the normal format is similar to the output you get on the screen when scanning a target. Yo

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_nmap]
└─$ scp pentester@{target_ip}:/home/pentester/* .
The authenticity of host '{target_ip} ({target_ip})' can't be established.
ED25519 key fingerprint is SHA256:drgx1ZnW22fT2iGivFuICFNJT4sLkAkVfBzZj59hPF8.
This key is not known by any other names
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '{target_ip}' (ED25519) to the list of known hosts.
pentester@{target_ip}'s password: 
<REDACTED_SECRET>               100%   13KB  23.2KB/s   00:00    
scan_172_17_network.nmap                100%   17KB  44.4KB/s   00:00

**Expected:** pentester@TryHackMe$ cat 10.10.90.55_scan.nmap 
# Nmap 7.60 scan initiated Fri Sep 10 05:14:19 2021 as: nmap -sS -sV -O -oN 10.10.90.55_scan MACHINE_IP
Nmap scan report for {target_ip}
Host is up (0.00086s latency).
Not shown: 994 closed ports
PORT    STATE SERVICE VERSION
22/tcp  open  ssh     OpenSSH 6.7p1 Debian 5+deb8u8 (protocol 2.0)
25/tcp  open  smtp    Postfix smtpd
80/tcp  open  http    nginx 1.6.2
110/tcp open  pop3    Dovecot pop3d
111/tcp open  rpcbind 2-4 (RPC #100000)
143/tcp open  imap    Dovecot imapd
MAC Address: 02:A0:E7:B5:B6:C5 (Unknown)
Device type: general purpose
Running: Linux 3.X
OS CPE: cpe:/o:linux:linux_kernel:3.13
OS details: Linux 3.13
Network Distance: 1 hop
Service Info: Host:  debra2.thm.local; OS: Linux; CPE: cpe:/o:linux:linux_kernel

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
# Nmap done at Fri Sep 10 05:14:28 2021 -- 1 IP address (1 host up) scanned in 9.99 seconds
...
┌──(kali㉿kali)-[~/Downloads/learning_nmap]
└─$ sudo nmap -sS --script "ssh2-enum-algos" {target_ip} -oN NormalMode
Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 22:17 EDT
Nmap scan report for {target_ip}
Host is up

### analysis: Saving the Output (command 3)

Whenever you run a Nmap scan, it is only reasonable to save the results in a file. Selecting and adopting a good naming convention for your filenames is also crucial. The number of files can quickly grow and hinder your ability to find a previous scan result. The three main formats are: Normal Grepable (grepable) XML There is a fourth one that we cannot recommend: Script Kiddie Normal As the name implies, the normal format is similar to the output you get on the screen when scanning a target. Yo

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/learning_nmap]
└─$ grep https scan_172_17_network.gnmap
Host: {target_ip} ()   Ports: 22/closed/tcp//ssh///, 80/open/tcp//http///, 443/open/tcp//https///        Ignored State: filtered (997)
Host: {target_ip} ()  Ports: 22/open/tcp//ssh///, 53/open/tcp//domain///, 80/open/tcp//http///, 443/open/tcp//https///  Ignored State: closed (996)
Host: {target_ip} ()  Ports: 22/closed/tcp//ssh///, 80/open/tcp//http///, 443/open/tcp//https///        Ignored State: filtered (997)

**Expected:** pentester@TryHackMe$ cat 10.10.90.55_scan.nmap 
# Nmap 7.60 scan initiated Fri Sep 10 05:14:19 2021 as: nmap -sS -sV -O -oN 10.10.90.55_scan MACHINE_IP
Nmap scan report for {target_ip}
Host is up (0.00086s latency).
Not shown: 994 closed ports
PORT    STATE SERVICE VERSION
22/tcp  open  ssh     OpenSSH 6.7p1 Debian 5+deb8u8 (protocol 2.0)
25/tcp  open  smtp    Postfix smtpd
80/tcp  open  http    nginx 1.6.2
110/tcp open  pop3    Dovecot pop3d
111/tcp open  rpcbind 2-4 (RPC #100000)
143/tcp open  imap    Dovecot imapd
MAC Address: 02:A0:E7:B5:B6:C5 (Unknown)
Device type: general purpose
Running: Linux 3.X
OS CPE: cpe:/o:linux:linux_kernel:3.13
OS details: Linux 3.13
Network Distance: 1 hop
Service Info: Host:  debra2.thm.local; OS: Linux; CPE: cpe:/o:linux:linux_kernel

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
# Nmap done at Fri Sep 10 05:14:28 2021 -- 1 IP address (1 host up) scanned in 9.99 seconds
...
┌──(kali㉿kali)-[~/Downloads/learning_nmap]
└─$ sudo nmap -sS --script "ssh2-enum-algos" {target_ip} -oN NormalMode
Starting Nmap 7.92 ( https://nmap.org ) at 2022-08-30 22:17 EDT
Nmap scan report for {target_ip}
Host is up

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Nmap Post Port Scans.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Nmap%20Post%20Port%20Scans.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
