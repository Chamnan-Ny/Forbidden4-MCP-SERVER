# Subdomain Enumeration

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C52D13E22022F640`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Subdomain Enumeration.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Subdomain%20Enumeration.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Subdomain enumeration is the process of finding valid subdomains for a domain, but why do we do this? We do this to expand our attack surface to try and discover more potential points of vulnerability. We will explore three different subdomain enumeration methods: Brute Force, OSINT (Open-Source Intelligence) and Virtual Host. Start the machine and then move onto the next task. What is a subdomain enumeration method beginning with B? Brute Force* What is a subdomain enumeration method beginning with O? OSINT* What is a subdomain enumeration method beginning with V? Virtual Host*

## Concept

Subdomain enumeration is the process of finding valid subdomains for a domain, but why do we do this? We do this to expand our attack surface to try and discover more potential points of vulnerability. We will explore three different subdomain enumeration methods: Brute Force, OSINT (Open-Source Intelligence) and Virtual Host. Start the machine and then move onto the next task. What is a subdomain enumeration method beginning with B? Brute Force* What is a subdomain enumeration method beginning with O? OSINT* What is a subdomain enumeration method beginning with V? Virtual Host*

## Objective

Reproduce the documented solution for Subdomain Enumeration and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- OSINT - SSL/TLS Certificates
- OSINT - Search Engines
- OSINT - Search Engines (command 2)
- OSINT - Search Engines (command 3)

## Tools

ffuf, netcat, file, john, radare2, whois

## Phases

### analysis: OSINT - SSL/TLS Certificates

SSL/TLS Certificates When an SSL/TLS (Secure Sockets Layer/Transport Layer Security) certificate is created for a domain by a CA (Certificate Authority), CA's take part in what's called "Certificate Transparency (CT) logs". These are publicly accessible logs of every SSL/TLS certificate created for a domain name. The purpose of Certificate Transparency logs is to stop malicious and accidentally made certificates from being used. We can use this service to our advantage to discover subdomains bel

Documented artifact:
3833434859 	2020-12-26 	2020-12-26 	2021-03-26 	store.tryhackme.com 	store.tryhackme.com 	C=US, O=Let's Encrypt, CN=R3

**Expected:** shows current and historical results.

### analysis: OSINT - Search Engines

Search Engines Search engines contain trillions of links to more than a billion websites, which can be an excellent resource for finding new subdomains. Using advanced search methods on websites like Google, such as the site: filter, can narrow the search results. For example, "-site:www.domain.com site:*.domain.com" would only contain results leading to the domain name domain.com but exclude any links to www.domain.com; therefore, it shows us only subdomain names belonging to domain.com. Go to

**Expected:** ### DNS Bruteforce 

Bruteforce DNS (Domain Name System) enumeration is the method of trying tens, hundreds, thousands or even millions of different possible subdomains from a pre-defined list of commonly used subdomains. Because this method requires many requests, we automate it with tools to make the process quicker. In this instance, we are using a tool called dnsrecon to perform this. Click the "View Site" button to open the static site, press the "Run DNSrecon Request" button to start the simulation, and then answer the question below.
...
What is the first subdomain discovered? *delta*

What is the second subdomain discovered? *yellow*

[[Attacking Kerberos]]

### analysis: OSINT - Search Engines (command 2)

Search Engines Search engines contain trillions of links to more than a billion websites, which can be an excellent resource for finding new subdomains. Using advanced search methods on websites like Google, such as the site: filter, can narrow the search results. For example, "-site:www.domain.com site:*.domain.com" would only contain results leading to the domain name domain.com but exclude any links to www.domain.com; therefore, it shows us only subdomain names belonging to domain.com. Go to

Documented artifact:
What is the first subdomain found with the dnsrecon tool? *api.acmeitsupport.thm*

###  OSINT - Sublist3r 

Automation Using Sublist3r

To speed up the process of OSINT subdomain discovery, we can automate the above methods with the help of tools like Sublist3r, click the "View Site" button to open up the static site and run the sublist3r simulation to discover a new subdomain that will help answer the question below.

**Expected:** ### DNS Bruteforce 

Bruteforce DNS (Domain Name System) enumeration is the method of trying tens, hundreds, thousands or even millions of different possible subdomains from a pre-defined list of commonly used subdomains. Because this method requires many requests, we automate it with tools to make the process quicker. In this instance, we are using a tool called dnsrecon to perform this. Click the "View Site" button to open the static site, press the "Run DNSrecon Request" button to start the simulation, and then answer the question below.
...
What is the first subdomain discovered? *delta*

What is the second subdomain discovered? *yellow*

[[Attacking Kerberos]]

### analysis: OSINT - Search Engines (command 3)

Search Engines Search engines contain trillions of links to more than a billion websites, which can be an excellent resource for finding new subdomains. Using advanced search methods on websites like Google, such as the site: filter, can narrow the search results. For example, "-site:www.domain.com site:*.domain.com" would only contain results leading to the domain name domain.com but exclude any links to www.domain.com; therefore, it shows us only subdomain names belonging to domain.com. Go to

Documented artifact:
What is the first subdomain discovered by sublist3r? *web55.acmeitsupport.thm*

### Virtual Hosts 

Some subdomains aren't always hosted in publically accessible DNS results, such as development versions of a web application or administration portals. Instead, the DNS record could be kept on a private DNS server or recorded on the developer's machines in their /etc/hosts file (or c:\windows\system32\drivers\etc\hosts file for Windows users) which maps domain names to IP addresses. 

Because web servers can host multiple websites from one server when a website is requested from a client, the server knows which website the client wants from the Host header. We can utilise this host header by making changes to it and monitoring the response to see if we've discovered a new website.

Like with DNS Bruteforce, we can automate this process by using a wordlist of commonly used subdomains.

Start an AttackBox and then try the following command against the Acme IT Support

**Expected:** ### DNS Bruteforce 

Bruteforce DNS (Domain Name System) enumeration is the method of trying tens, hundreds, thousands or even millions of different possible subdomains from a pre-defined list of commonly used subdomains. Because this method requires many requests, we automate it with tools to make the process quicker. In this instance, we are using a tool called dnsrecon to perform this. Click the "View Site" button to open the static site, press the "Run DNSrecon Request" button to start the simulation, and then answer the question below.
...
What is the first subdomain discovered? *delta*

What is the second subdomain discovered? *yellow*

[[Attacking Kerberos]]

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Subdomain Enumeration.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Subdomain%20Enumeration.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
