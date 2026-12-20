# jina 05 onix 09 ra ra 2 tryhackme walkthrough 5009b4a4c22e

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D047BAD9053093C6`
> Repository: local/clean-dc8624e64c
> Original path: jina_05_onix-09-ra-ra-2-tryhackme-walkthrough-5009b4a4c22e.md
> Source: 
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Title: {Ra & Ra 2} — TryHackMe Walkthrough URL Source: https://medium.com/@onix.09/ra-ra-2-tryhackme-walkthrough-5009b4a4c22e Published Time: 2026-07-06T16:04:32Z Markdown Content: https://medium.com/@onix.09?source=post_page---byline--5009b4a4c22e------------------------------------------ 17 min read Jul 6, 2026 TL;DR Walkthrough to the TryHackMe Ra practice VM, including a few things I didn’t see on the linked write-ups. A full list of our TryHackMe walkthroughs and cheatsheets is here. Background I realized I should start these off with some hints: There are no ASREPRoastable or Kerberoastable users There is a webserver running on the DC If there were hidden pages on the webserver, I didn’t find them There are share drives with useful data Bear in mind the rights held by the Account Operators group in AD I’m not the most original out there, so I needed a few hints to get through this

## Concept

Title: {Ra & Ra 2} — TryHackMe Walkthrough URL Source: https://medium.com/@onix.09/ra-ra-2-tryhackme-walkthrough-5009b4a4c22e Published Time: 2026-07-06T16:04:32Z Markdown Content: https://medium.com/@onix.09?source=post_page---byline--5009b4a4c22e------------------------------------------ 17 min read Jul 6, 2026 TL;DR Walkthrough to the TryHackMe Ra practice VM, including a few things I didn’t see on the linked write-ups. A full list of our TryHackMe walkthroughs and cheatsheets is here. Background I realized I should start these off with some hints: There are no ASREPRoastable or Kerberoastable users There is a webserver running on the DC If there were hidden pages on the webserver, I didn’t find them There are share drives with useful data Bear in mind the rights held by the Account Operators group in AD I’m not the most original out there, so I needed a few hints to get through this

## Objective

Reproduce the documented solution for jina 05 onix 09 ra ra 2 tryhackme walkthrough 5009b4a4c22e and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Get Onix.09’s stories in your inbox
- Get Onix.09’s stories in your inbox (command 2)
- Get Onix.09’s stories in your inbox (command 3)

## Tools

nmap, nikto, netcat, python, strings, file, hashcat, john, openssl, smbclient, crackmapexec, impacket, responder, evil-winrm, dig

## Phases

### analysis: Get Onix.09’s stories in your inbox

Join Medium for free to get updates from this writer. Remember me for faster sign in Story WindCorp recently had a security-breach. Since then they have hardened their infrastructure, learning from their mistakes. But maybe not enough? You have managed to enter their local network… Happy Hacking! Created by @4nqr34z and @theart42 (Give it at least 5 minutes to boot) [https://selfservice.dev.windcorp.thm/backup/](https://selfservice.dev.windcorp.thm/backup/](https://selfservice.dev.windcorp.thm/b

Documented artifact:
kali@kali:~/CTFs/tryhackme/Ra 2$ nikto -h {target_ip}  
- Nikto v2.1.6  
 — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — -  
+ Target IP: {target_ip}  
+ Target Hostname: {target_ip}  
+ Target Port: 80  
+ Start Time: 2020–10–17 22:18:21 (GMT2)  
 — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — -  
+ Server: Microsoft-IIS/10.0  
+ Retrieved x-powered-by header: ASP.NET  
+ The anti-clickjacking X-Frame-Options header is not present.  
+ The X-XSS-Protection header is not defined. This header can hint to the user agent to protect against some forms of XSS  
+ The X-Content-Type-Options header is not set. This could allow the user agent to render the content of the site in a different fashion to the MIME type  
+ Root page / redirects to: [https://fire.windcorp.thm/](https://fire.windcorp.thm/)  
+ Retrieved x-aspnet-version header: 4.0.30319  
+ No CGI Directories found (use ‘-C all’ to force check all possible

**Expected:** kali@kali:~/CTFs/tryhackme/Ra 2$ sudo nmap -A -sS -sC -sV -O {target_ip}  
[sudo] password for kali:  
Starting Nmap 7.80 ( [https://nmap.org](https://nmap.org/) ) at 2020–10–17 22:11 CEST  
Nmap scan report for {target_ip}  
Host is up (0.061s latency).  
Not shown: 978 filtered ports  
PORT STATE SERVICE VERSION  
53/tcp open domain?  
| fingerprint-strings:  
| DNSVersionBindReqTCP:  
| version  
|_ bind  
80/tcp open http Microsoft IIS httpd 10.0  
|_http-server-header: Microsoft-IIS/10.0  
|_http-title: Did not follow redirect to [https://fire.windcorp.thm/](https://fire.windcorp.thm/)  
88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2020–10–17 20:11:36Z)  
135/tcp open msrpc Microsoft Windows RPC  
139/tcp open netbios-ssn Microsoft Windows netbios-ssn  
389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: windcorp.thm0., Site: Default-First-Site-Name)  
| ssl-cert: Subject: commonName=fire.windcorp.thm  
| Subject Alternative Name: DNS:fire.win
...
kali@kali:~/CTFs/tryhackme/Ra 2$ sudo /opt/dirsearch/dirsearch.py -u [https://fire.windcorp.thm](https://fire.windcorp.thm/) -E -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -l

### analysis: Get Onix.09’s stories in your inbox (command 2)

Join Medium for free to get updates from this writer. Remember me for faster sign in Story WindCorp recently had a security-breach. Since then they have hardened their infrastructure, learning from their mistakes. But maybe not enough? You have managed to enter their local network… Happy Hacking! Created by @4nqr34z and @theart42 (Give it at least 5 minutes to boot) [https://selfservice.dev.windcorp.thm/backup/](https://selfservice.dev.windcorp.thm/backup/](https://selfservice.dev.windcorp.thm/b

Documented artifact:
kali@kali:~/CTFs/tryhackme/Ra 2$ dig windcorp.thm any [@10](http://twitter.com/10).10.34.115

; > DiG 9.16.2-Debian > windcorp.thm any [@10](http://twitter.com/10).10.34.115  
;; global options: +cmd  
;; Got answer:  
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 57046  
;; flags: qr aa rd ra; QUERY: 1, ANSWER: 5, AUTHORITY: 0, ADDITIONAL: 3

;; OPT PSEUDOSECTION:  
; EDNS: version: 0, flags:; udp: 4000  
;; QUESTION SECTION:  
;windcorp.thm. IN ANY

;; ANSWER SECTION:  
windcorp.thm. 600 IN A {target_ip}  
windcorp.thm. 600 IN A {target_ip}  
windcorp.thm. 3600 IN NS fire.windcorp.thm.  
windcorp.thm. 3600 IN SOA fire.windcorp.thm. hostmaster.windcorp.thm. 291 900 600 86400 3600  
windcorp.thm. 86400 IN TXT “<REDACTED_FLAG>”

;; ADDITIONAL SECTION:  
fire.windcorp.thm. 3600 IN A {target_ip}  
fire.windcorp.thm. 3600 IN A {target_ip}

;; Query time: 40 msec  
;; SERVER: {target_ip}#53({target_ip})  
;; WHEN: Sat Oct 17 22:15:18 CEST 2020  
;; MSG SIZE rcvd

**Expected:** kali@kali:~/CTFs/tryhackme/Ra 2$ sudo nmap -A -sS -sC -sV -O {target_ip}  
[sudo] password for kali:  
Starting Nmap 7.80 ( [https://nmap.org](https://nmap.org/) ) at 2020–10–17 22:11 CEST  
Nmap scan report for {target_ip}  
Host is up (0.061s latency).  
Not shown: 978 filtered ports  
PORT STATE SERVICE VERSION  
53/tcp open domain?  
| fingerprint-strings:  
| DNSVersionBindReqTCP:  
| version  
|_ bind  
80/tcp open http Microsoft IIS httpd 10.0  
|_http-server-header: Microsoft-IIS/10.0  
|_http-title: Did not follow redirect to [https://fire.windcorp.thm/](https://fire.windcorp.thm/)  
88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2020–10–17 20:11:36Z)  
135/tcp open msrpc Microsoft Windows RPC  
139/tcp open netbios-ssn Microsoft Windows netbios-ssn  
389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: windcorp.thm0., Site: Default-First-Site-Name)  
| ssl-cert: Subject: commonName=fire.windcorp.thm  
| Subject Alternative Name: DNS:fire.win
...
kali@kali:~/CTFs/tryhackme/Ra 2$ sudo /opt/dirsearch/dirsearch.py -u [https://fire.windcorp.thm](https://fire.windcorp.thm/) -E -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -l

### analysis: Get Onix.09’s stories in your inbox (command 3)

Join Medium for free to get updates from this writer. Remember me for faster sign in Story WindCorp recently had a security-breach. Since then they have hardened their infrastructure, learning from their mistakes. But maybe not enough? You have managed to enter their local network… Happy Hacking! Created by @4nqr34z and @theart42 (Give it at least 5 minutes to boot) [https://selfservice.dev.windcorp.thm/backup/](https://selfservice.dev.windcorp.thm/backup/](https://selfservice.dev.windcorp.thm/b

Documented artifact:
kali@kali:~/CTFs/tryhackme/Ra 2$ /usr/share/john/pfx2john.py cert.pfx > hash  
kali@kali:~/CTFs/tryhackme/Ra 2$ john hash — wordlist=/usr/share/wordlists/rockyou.txt  
Using default input encoding: UTF-8  
Loaded 1 password hash (pfx [PKCS12 PBE (.pfx, .p12) (SHA-1 to SHA-512) 256/256 AVX2 8x])  
Cost 1 (iteration count) is 2000 for all loaded hashes  
Cost 2 (mac-type [1:SHA1 224:SHA224 256:SHA256 384:SHA384 512:SHA512]) is 256 for all loaded hashes  
Will run 2 OpenMP threads  
Press ‘q’ or Ctrl-C to abort, almost any other key for status  
ganteng (cert.pfx)  
1g 0:00:00:00 DONE (2020–10–17 22:34) 5.882g/s 12047p/s 12047c/s 12047C/s clover..lovers1  
Use the “ — show” option to display all of the cracked passwords reliably  
Session completed

kali@kali:~/CTFs/tryhackme/Ra 2$ openssl pkcs12 -in cert.pfx -nocerts -out key.pem -nodes  
Enter Import Password:  
<REDACTED_SECRET> 2$ openssl pkcs12 -in cert.pfx -out crt.pem -clcerts -nokeys  
Enter Import Password:

**Expected:** kali@kali:~/CTFs/tryhackme/Ra 2$ sudo nmap -A -sS -sC -sV -O {target_ip}  
[sudo] password for kali:  
Starting Nmap 7.80 ( [https://nmap.org](https://nmap.org/) ) at 2020–10–17 22:11 CEST  
Nmap scan report for {target_ip}  
Host is up (0.061s latency).  
Not shown: 978 filtered ports  
PORT STATE SERVICE VERSION  
53/tcp open domain?  
| fingerprint-strings:  
| DNSVersionBindReqTCP:  
| version  
|_ bind  
80/tcp open http Microsoft IIS httpd 10.0  
|_http-server-header: Microsoft-IIS/10.0  
|_http-title: Did not follow redirect to [https://fire.windcorp.thm/](https://fire.windcorp.thm/)  
88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2020–10–17 20:11:36Z)  
135/tcp open msrpc Microsoft Windows RPC  
139/tcp open netbios-ssn Microsoft Windows netbios-ssn  
389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: windcorp.thm0., Site: Default-First-Site-Name)  
| ssl-cert: Subject: commonName=fire.windcorp.thm  
| Subject Alternative Name: DNS:fire.win
...
kali@kali:~/CTFs/tryhackme/Ra 2$ sudo /opt/dirsearch/dirsearch.py -u [https://fire.windcorp.thm](https://fire.windcorp.thm/) -E -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -l

## Source

- Repository: `local/clean-dc8624e64c`
- Path: `jina_05_onix-09-ra-ra-2-tryhackme-walkthrough-5009b4a4c22e.md`
- Commit: ``
- URL: 

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
