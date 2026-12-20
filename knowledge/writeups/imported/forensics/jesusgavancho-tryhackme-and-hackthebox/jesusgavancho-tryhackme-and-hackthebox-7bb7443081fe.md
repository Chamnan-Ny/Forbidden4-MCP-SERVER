# Phishing Emails 4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A81DE5AE0FF3507D`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Phishing Emails 4.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Phishing%20Emails%204.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

DMARC es un mecanismo de autenticación de correo electrónico. Ha sido diseñado para otorgar a los propietarios de dominios de correo electrónico la capacidad de proteger su dominio frente a su uso no autorizado, comúnmente conocido como email spoofing. There are various actions a defender can take to help protect the users from falling victim to a malicious email. Some examples of these actions are listed below: Email Security (SPF, DKIM, DMARC) SPAM Filters (flags or blocks incoming emails based on reputation) Email Labels (alert users that an incoming email is from an outside source) Email Address/Domain/URL Blocking (based on reputation or explicit denylist) Attachment Blocking (based on

## Concept

In this task, you'll move beyond SMTP codes and analyze trivial SMTP traffic. The reference below may assist you with this task: https://www.wireshark.org/docs/dfref/i/imf.html What port is the SMTP traffic using? 25* How many packets are specifically SMTP? 512* What is the source IP address for all the SMTP traffic? {target_ip}* What is the filename of the third file attachment? attachment.scr* How about the last file attachment? .zip*

## Objective

Reproduce the documented solution for Phishing Emails 4 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- DKIM (DomainKeys Identified Mail)
- SMTP Status Codes

## Tools

nmap, netcat, file, wireshark

## Phases

### analysis: DKIM (DomainKeys Identified Mail)

What is DKIM? Per dmarcian, "DKIM stands for DomainKeys Identified Mail and is used for the authentication of an email that’s being sent. Like SPF, DKIM is an open standard for email authentication that is used for DMARC alignment. A DKIM record exists in the DNS, but it is a bit more complicated than SPF. DKIM’s advantage is that it can survive forwarding, which makes it superior to SPF and a foundation for securing your email." How does a DKIM record look like? An explanation of the above reco

Documented artifact:
v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAxTQIC7vZAHHZ7WVv/5x/qH1RAgMQI+y6Xtsn73rWOgeBQjHKbmIEIlgrebyWWFCXjmzIP0NYJrGehenmPWK5bF/TRDstbM8uVQCUWpoRAHzuhIxPSYW6k/w2+HdCECF2gnGmmw1cT6nHjfCyKGsM0On0HDvxP8I5YQIIlzNigP32n1hVnQP+UuInj0wLIdOBIWkHdnFewzGK2+qjF2wmEjx+vqHDnxdUTay5DfTGaqgA9AKjgXNjLEbKlEWvy0tj7UzQRHd24a5+2x/R4Pc7PF/y6OxAwYBZnEPO0sJwio4uqL9CYZcvaHGCLOIMwQmNTPMKGC9nt3PSjujfHUBX3wIDAQAB

### analysis: SMTP Status Codes

In this task, you'll examine a PCAP file with SMTP traffic. You'll only focus on SMTP codes in this task. You must be familiar with Wireshark and packet analysis to answer the questions below. Here are two resources to assist you with this task: https://www.wireshark.org/docs/dfref/s/smtp.html https://www.mailersend.com/blog/smtp-codes What Wireshark filter can you use to narrow down the packet output using SMTP status codes? smtp.response.code* Per the network traffic, what was the message for

**Expected:** ┌──(kali㉿kali)-[~]
└─$ cd Downloads/PHishing          
                                                                                                             
┌──(kali㉿kali)-[~/Downloads/PHishing]
└─$ nc -nvlp 4444 > traffic.pcap   
Ncat: Version 7.92 ( https://nmap.org/ncat )
Ncat: Listening on :::4444
Ncat: Listening on 0.0.0.0:4444
Ncat: Connection from {target_ip}.
Ncat: Connection from {target_ip}:41134.
^C
                                                                                                             
┌──(kali㉿kali)-[~/Downloads/PHishing]
└─$ ls -lah             
total 888K
drwxr-xr-x  2 kali kali 4.0K Oct 17 13:16 .
drwxr-xr-x 66 kali kali 4.0K Oct 17 12:06 ..
-rw-r--r--  1 kali kali  34K Apr  9  2022 Email1.eml
-rw-r--r--  1 kali kali 310K Dec 14  2017 Email2.eml
-rw-r--r--  1 kali kali 115K Oct 13  2021 Email3.eml
-rw-r--r--  1 kali kali  57K Oct 14 14:13 Phish3Case1.eml
-rw-r--r--  1 kali kali 354K Oct 17 13:17 traffic.pcap

ubuntu@ip-10-10-24-199:~/Deskt

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Phishing Emails 4.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Phishing%20Emails%204.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
