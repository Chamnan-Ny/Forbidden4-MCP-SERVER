---
id: challenge-phishing-emails-4-3df9bd
name: Phishing Emails 4
description: DMARC es un mecanismo de autenticación de correo electrónico. Ha sido diseñado para otorgar a los propietarios de dominios de correo electrónico la capacidad de proteger su dominio frente a su uso no autorizado, comúnmente conocido como email spoofing. There are various actions a defender can take to help protect the users from falling victim to a malicious email. Some examples of these actions are listed below: Email Security (SPF, DKIM, DMARC) SPAM Filters (flags or blocks incoming emails based on reputation) Email Labels (alert users that an incoming email is from an outside source) Email A
category: forensics
triggers: [phishing emails 4, network_forensics, unknown, phishing, emails]
tools: [nmap, netcat, file, wireshark]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-7bb7443081fe
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Phishing Emails 4

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-7bb7443081fe.json` (`TECH-A81DE5AE0FF3507D`)
**Source validation:** `imported`

## When to use

- Phishing Emails 4
- network_forensics
- Unknown

## Steps

### 1. DKIM (DomainKeys Identified Mail)

What is DKIM? Per dmarcian, "DKIM stands for DomainKeys Identified Mail and is used for the authentication of an email that’s being sent. Like SPF, DKIM is an open standard for email authentication that is used for DMARC alignment. A DKIM record exists in the DNS, but it is a bit more complicated than SPF. DKIM’s advantage is that it can survive forwarding, which makes it superior to SPF and a foundation for securing your email." How does a DKIM record look like? An explanation of the above reco Documented artifact: v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAxTQIC7vZAHHZ7WVv/5x/qH1RAgMQI+y6Xtsn73rWOgeBQjHKbmIEIlgrebyWWFCXjmzIP0NYJrGehenmPWK5bF/TRDstbM8uVQCUWpoRAHzuhIxPSYW6k/w2+HdCECF2gnGmmw1cT6nHjfCyKGsM0On0HDvxP8I5YQIIlzNigP32n1hVnQP+UuInj0wLIdOBIWkHdnFewzGK2+qjF2wmEjx+vqHDnxdUTay5DfTGaqgA9AKjgXNjLEbKlEWvy0tj7UzQRHd24a5+2x/R4Pc7PF/y6OxAwYBZnEPO0sJwio4uqL9CYZcvaHGCLOIMwQmNTPMKGC9nt3PSjujfHUBX3wIDAQAB

### 2. SMTP Status Codes

In this task, you'll examine a PCAP file with SMTP traffic. You'll only focus on SMTP codes in this task. You must be familiar with Wireshark and packet analysis to answer the questions below. Here are two resources to assist you with this task: https://www.wireshark.org/docs/dfref/s/smtp.html https://www.mailersend.com/blog/smtp-codes What Wireshark filter can you use to narrow down the packet output using SMTP status codes? smtp.response.code* Per the network traffic, what was the message for

**Expected:** ┌──(kali㉿kali)-[~] └─$ cd Downloads/PHishing ┌──(kali㉿kali)-[~/Downloads/PHishing] └─$ nc -nvlp 4444 > traffic.pcap Ncat: Version 7.92 ( https://nmap.org/ncat ) Ncat: Listening on :::4444 Ncat: Listening on 0.0.0.0:4444 Ncat: Connection from {target_ip}. Ncat: Connection from {target_ip}:41134. ^C ┌──(kali㉿kali)-[~/Downloads/PHishing] └─$ ls -lah total 888K drwxr-xr-x 2 kali kali 4.0K Oct 17 13:16 . drwxr-xr-x 66 kali kali 4.0K Oct 17 12:06 .. -rw-r--r-- 1 kali kali 34K Apr 9 2022 Email1.eml -rw

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
