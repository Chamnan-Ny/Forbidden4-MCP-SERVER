# Information Gathering

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-85C00B5AE10C4F27`
> Repository: 0xsyr0/Awesome-Cybersecurity-Handbooks
> Original path: handbooks/01_information_gathering.md
> Source: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/01_information_gathering.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Amass Banner Grabbing Common Ports dmitry DMARC DNS dnsenum dnsrecon Enyx finger Fscan MASSCAN memcached Naabu netdiscover NetBIOS Nmap onesixtyone Outlook Web Access (OWA) Port Scanning SMTP SNMP snmp-check SNMP-MIBS-Downloader snmpwalk SPF sslscan sslyze subfinder tcpdump Time To Live (TTL) and TCP Window Size Values UDPz

## Concept

Amass Banner Grabbing Common Ports dmitry DMARC DNS dnsenum dnsrecon Enyx finger Fscan MASSCAN memcached Naabu netdiscover NetBIOS Nmap onesixtyone Outlook Web Access (OWA) Port Scanning SMTP SNMP snmp-check SNMP-MIBS-Downloader snmpwalk SPF sslscan sslyze subfinder tcpdump Time To Live (TTL) and TCP Window Size Values UDPz

## Objective

Reproduce the documented solution for Information Gathering and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Amass
- Banner Grabbing
- dmitry
- DMARC

## Tools

nmap, curl, netcat, python, strings, file, tcpdump, subfinder, amass, whois, dig, nslookup

## Phases

### analysis: Amass

https://github.com/OWASP/Amass

```bash
amass enum -d 
amass intel --asn 
amass intel --asn  -list
amass enum -active -d  -p 80,443,8080
```

### analysis: Banner Grabbing

https://book.hacktricks.xyz/pentesting/pentesting-imap#banner-grabbing

```bash
nc -v  80
telnet  80
curl -vX
```

### analysis: dmitry

Perform the documented dmitry step.

```bash
dmitry -p
```

### analysis: DMARC

Perform the documented DMARC step.

```bash
dig txt _dmarc. | grep dmarc
```

### analysis: DNS

Perform the documented DNS step.

```bash
whois 
dig @ -x 
dig {a|txt|ns|mx} 
dig {a|txt|ns|mx}  @ns1.
dig axfr @     // zone transfer - needs 53/TCP
host -t {a|txt|ns|mx} 
host -a 
host -l  ns1.
nslookup -> set type=any -> ls -d 
for sub in $(cat subDOMAINs.txt);do host $sub.<DOMAIN:|grep "has.address";done
```

### enumeration: dnsenum

Perform the documented dnsenum step.

```bash
dnsenum 
dnsenum --threads 64 --dnsserver  -f /usr/share/seclists/Discovery/DNS/subdomains-top1million-110000.txt
```

### recon: dnsrecon

Perform the documented dnsrecon step.

```bash
sudo vi /etc/hosts
dnsrecon -r {target_ip}/24 -n 
dnsrecon -r {target_ip}/24 -n 
dnsrecon -d  -t axfr @ns2.
```

### analysis: Grabbing IPv6 Address

Perform the documented Grabbing IPv6 Address step.

```bash
python enyx.py 2c public
```

### analysis: finger Port 79/TCP

https://github.com/pentestmonkey/finger-user-enum

```bash
finger root@
finger "|/bin/id@"

msf6 > use auxiliary/scanner/finger/finger_users
```

### analysis: finger Port 79/TCP (command 2)

https://github.com/pentestmonkey/finger-user-enum

```bash
./finger-user-enum.pl -U users.txt -t
```

### recon: Fscan

Perform the documented Fscan step.

```bash
./fscan -h  -np
```

### recon: Fscan (command 2)

Perform the documented Fscan step.

```bash
PS C:\> .\fscan.exe -h  -nobr -nopoc
```

## Source

- Repository: `0xsyr0/Awesome-Cybersecurity-Handbooks`
- Path: `handbooks/01_information_gathering.md`
- Commit: `c5672bdd871a4f128abb237eaf677770874d5651`
- URL: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/01_information_gathering.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
