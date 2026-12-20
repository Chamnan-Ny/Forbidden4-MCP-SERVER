# 53 - Pentesting DNS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E61C4B061B46985`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-dns.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-dns.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

The Domain Name System (DNS) serves as the internet's directory, allowing users to access websites through easy-to-remember domain names like google.com or facebook.com, instead of the numeric Internet Protocol (IP) addresses. By translating domain names into IP addresses, the DNS ensures web browsers can quickly load internet resources, simplifying how we navigate the online world. Default port: 53

## Concept

The Domain Name System (DNS) serves as the internet's directory, allowing users to access websites through easy-to-remember domain names like google.com or facebook.com, instead of the numeric Internet Protocol (IP) addresses. By translating domain names into IP addresses, the DNS ensures web browsers can quickly load internet resources, simplifying how we navigate the online world. Default port: 53

## Objective

Reproduce the documented solution for 53 - Pentesting DNS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Banner Grabbing
- Any record
- Zone Transfer

## Tools

nmap, radare2, dig, nslookup

## Phases

### analysis: **Basic Information**

The Domain Name System (DNS) serves as the internet's directory, allowing users to access websites through easy-to-remember domain names like google.com or facebook.com, instead of the numeric Internet Protocol (IP) addresses. By translating domain names into IP addresses, the DNS ensures web browsers can quickly load internet resources, simplifying how we navigate the online world. Default port: 53

**Expected:** PORT     STATE SERVICE  REASON
53/tcp   open  domain  Microsoft DNS 6.1.7601 (1DB15D39) (Windows Server 2008 R2 SP1)
5353/udp open  zeroconf udp-response
53/udp   open  domain  Microsoft DNS 6.1.7601 (1DB15D39) (Windows Server 2008 R2 SP1)

### analysis: **Banner Grabbing**

There aren't banners in DNS but you can gran the macgic query for version.bind. CHAOS TXT which will work on most BIND nameservers.\ You can perform this query using dig: Moreover, the tool fpdns can also fingerprint the server. It's also possible to grab the banner also with a nmap script:

```bash
dig version.bind CHAOS TXT @DNS
```

**Expected:** --script dns-nsid

### analysis: **Any record**

The record ANY will ask the DNS server to return all the available entries that it is willing to disclose.

```bash
dig any victim.com @
```

**Expected:** return all the available entries that it is willing to disclose.

### analysis: **Zone Transfer**

This procedure is abbreviated Asynchronous Full Transfer Zone (AXFR).

```bash
dig axfr @ #Try zone transfer without domain
dig axfr @  #Try zone transfer guessing the domain
fierce --domain  --dns-servers  #Will try toperform a zone transfer against every authoritative name server and if this doesn'twork, will launch a dictionary attack
```

### analysis: DNS - Reverse BF

{% hint style="info" %} If you are able to find subdomains resolving to internal IP-addresses, you should try to perform a reverse dns BF to the NSs of the domain asking for that IP range. {% endhint %} Another tool to do so: https://github.com/amine7536/reverse-scan You can query reverse IP ranges to https://bgp.he.net/net/{target_ip}/24#\_dns (this tool is also helpful with BGP).

```bash
dnsrecon -r {target_ip}/24 -n   #DNS reverse of all of the addresses
dnsrecon -r {target_ip}/24 -n   #DNS reverse of all of the addresses
dnsrecon -r /24 -n    #DNS reverse of all of the addresses
dnsrecon -d active.htb -a -n  #Zone transfer
```

### analysis: IPv6

Brute force using "AAAA" requests to gather IPv6 of the subdomains. Bruteforce reverse DNS in using IPv6 addresses

```bash
dnsdict6 -s -t
```

### analysis: IPv6 (command 2)

Brute force using "AAAA" requests to gather IPv6 of the subdomains. Bruteforce reverse DNS in using IPv6 addresses

```bash
dnsrevenum6 pri.authdns.ripe.net 2001:67c:2e8::/48 #Will use the dns pri.authdns.ripe.net
```

### analysis: DNS Recursion DDoS

If DNS recursion is enabled, an attacker could spoof the origin on the UDP packet in order to make the DNS send the response to the victim server. An attacker could abuse ANY or DNSSEC record types as they use to have the bigger responses.\ The way to check if a DNS supports recursion is to query a domain name and check if the flag "ra" (_recursion available_) is in the response: Non available: Available: Instantly available setup for vulnerability assessment & penetration testing. Run a full pe

```bash
dig google.com A @
```

### analysis: Mail to nonexistent account

Through the examination of a nondelivery notification (NDN) triggered by an email sent to an invalid address within a target domain, valuable internal network details are often disclosed. The provided nondelivery report includes information such as: The generating server was identified as server.example.com. A failure notice for user@example.com with the error code #550 5.1.1 RESOLVER.ADR.RecipNotFound; not found was returned. Internal IP addresses and hostnames were disclosed in the original me

Documented artifact:
The original message headers were modified for anonymity and now present randomized data:

Generating server: server.example.com

user@example.com
#550 5.1.1 RESOLVER.ADR.RecipNotFound; not found ##

Original message headers:

Received: from MAILSERVER01.domain.example.com ({target_ip}) by
mailserver02.domain.example.com ({target_ip}) with Microsoft SMTP Server (TLS)
id {target_ip}; Mon, 25 May 2015 14:52:22 -0700
Received: from filter.example.com ({target_ip}) by
MAILSERVER01.domain.example.com ({target_ip}) with Microsoft SMTP Server (TLS)
id {target_ip}; Mon, 25 May 2015 14:51:22 -0700
X-ASG-Debug-ID: 1432576343-0614671716190e0d0001-zOQ9WJ
Received: from gateway.domainhost.com (gateway.domainhost.com [{target_ip}]) by
filter.example.com with ESMTP id xVNPkwaqGgdyH5Ag for user@example.com; Mon,
25 May 2015 14:52:13 -0700 (PDT)
X-Envelope-From: sender@anotherdomain.org
X-Apparent-Source-IP: {target_ip}

**Expected:** returned.

### analysis: Config files

Dangerous settings when configuring a Bind server:

Documented artifact:
host.conf
/etc/resolv.conf
/etc/bind/named.conf
/etc/bind/named.conf.local
/etc/bind/named.conf.options
/etc/bind/named.conf.log
/etc/bind/*

### analysis: HackTricks Automatic Commands

Instantly available setup for vulnerability assessment & penetration testing. Run a full pentest from anywhere with 20+ tools & features that go from recon to reporting. We don't replace pentesters - we develop custom tools, detection & exploitation modules to give them back some time to dig deeper, pop shells, and have fun. {% embed url="https://pentest-tools.com/" %} Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want

**Expected:** Protocol_Name: DNS    #Protocol Abbreviation if there is one.
Port_Number:  53     #Comma separated if there is more than one.
Protocol_Description: Domain Name Service        #Protocol Abbreviation Spelled out

Entry_1:
  Name: Notes
  Description: Notes for DNS
  Note: |
    #These are the commands I run every time I see an open DNS port

    dnsrecon -r {target_ip}/24 -n {IP} -d {Domain_Name}
    dnsrecon -r {target_ip}/24 -n {IP} -d {Domain_Name}
    dnsrecon -r {Network}{CIDR} -n {IP} -d {Domain_Name}
    dig axfr @{IP}
    dig axfr {Domain_Name} @{IP}
    nslookup
        SERVER {IP}
        127.0.0.1
        {IP}
        Domain_Name
        exit

    https://book.hacktricks.xyz/pentesting/pentesting-dns

Entry_2:
  Name: Banner Grab
  Description: Grab DNS Banner
  Command: dig version.bind CHAOS TXT @DNS

Entry_3:
  Name: Nmap Vuln Scan
  Description: Scan for Vulnerabilities with Nmap
  Command: nmap -n --script "(default and *dns*) or fcrdns or dns-srv-enum or dns-random-txid or

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-dns.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-dns.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
