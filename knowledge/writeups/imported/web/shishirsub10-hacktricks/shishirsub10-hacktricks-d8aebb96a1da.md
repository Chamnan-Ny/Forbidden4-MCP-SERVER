# 80,443 - Pentesting Web Methodology

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB5304234FBC38F1`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-web/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

In this methodology we are going to suppose that you are going to a attack a domain (or subdomain) and only that. So, you should apply this methodology to each discovered domain, subdomain or IP with undetermined web server inside the scope. [ ] Start by identifying the technologies used by the web server. Look for tricks to keep in mind during the rest of the test if you can successfully identify the tech. [ ] Any known vulnerability of the version of the technology? [ ] Using any well known tech? Any useful trick to extract more information? [ ] Any specialised scanner to run (like wpscan)? [ ] Launch general purposes scanners. You never know if they are going to find something or if the are going to find some interesting information. [ ] Start with the initial checks: robots, sitemap, 404 error and SSL/TLS scan (if HTTPS). [ ] Start spidering the web page: It's time to find all the po

## Concept

In this methodology we are going to suppose that you are going to a attack a domain (or subdomain) and only that. So, you should apply this methodology to each discovered domain, subdomain or IP with undetermined web server inside the scope. [ ] Start by identifying the technologies used by the web server. Look for tricks to keep in mind during the rest of the test if you can successfully identify the tech. [ ] Any known vulnerability of the version of the technology? [ ] Using any well known tech? Any useful trick to extract more information? [ ] Any specialised scanner to run (like wpscan)? [ ] Launch general purposes scanners. You never know if they are going to find something or if the are going to find some interesting information. [ ] Start with the initial checks: robots, sitemap, 404 error and SSL/TLS scan (if HTTPS). [ ] Start spidering the web page: It's time to find all the po

## Objective

Reproduce the documented solution for 80,443 - Pentesting Web Methodology and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Info
- Identify
- CMS scanners
- SSL/TLS vulnerabilites

## Tools

nmap, gobuster, ffuf, feroxbuster, dirb, nikto, burpsuite, netcat, python, file, hydra, openssl, dcode, git

## Phases

### analysis: Basic Info

The web service is the most common and extensive service and a lot of different types of vulnerabilities exists. Default port: 80 (HTTP), 443(HTTPS)

```bash
nc -v domain.com 80 # GET / HTTP/1.0
openssl s_client -connect domain.com:443 # GET / HTTP/1.0
```

**Expected:** PORT    STATE SERVICE
80/tcp  open  http
443/tcp open  ssl/https

### analysis: Identify

Check if there are known vulnerabilities for the server version that is running.\ The HTTP headers and cookies of the response could be very useful to identify the technologies and/or version being used. Nmap scan can identify the server version, but it could also be useful the tools whatweb, webtech or https://builtwith.com/: Search for vulnerabilities of the web application version

```bash
whatweb -a 1  #Stealthy
whatweb -a 3  #Aggresive
webtech -u 
webanalyze -host https://google.com -crawl 2
```

### recon: CMS scanners

If a CMS is used don't forget to run a scanner, maybe something juicy is found: Clusterd: JBoss, ColdFusion, WebLogic, Tomcat, Railo, Axis2, Glassfish\ CMSScan: WordPress, Drupal, Joomla, vBulletin websites for Security issues. (GUI)\ VulnX: Joomla, Wordpress, Drupal, PrestaShop, Opencart\ CMSMap: (W)ordpress, (J)oomla, (D)rupal or (M)oodle\ droopscan: Drupal, Joomla, Moodle, Silverstripe, Wordpress At this point you should already have some information of the web server being used by the client

```bash
cmsmap [-f W] -F -d 
wpscan --force update -e --url 
joomscan --ec -u 
joomlavs.rb #https://github.com/rastating/joomlavs
```

### analysis: **SSL/TLS vulnerabilites**

If the application isn't forcing the user of HTTPS in any part, then it's vulnerable to MitM If the application is sending sensitive data (passwords) using HTTP. Then it's a high vulnerability. Use testssl.sh to checks for vulnerabilities (In Bug Bounty programs probably these kind of vulnerabilities won't be accepted) and use a2sv to recheck the vulnerabilities: Information about SSL/TLS vulnerabilities: https://www.gracefulsecurity.com/tls-ssl-vulnerabilities/ https://www.acunetix.com/blog/art

```bash
./testssl.sh [--htmlfile] {target_ip}:443
#Use the --htmlfile to save the output inside an htmlfile also

# You can also use other tools, by testssl.sh at this momment is the best one (I think)
sslscan 
sslyze --regular
```

### analysis: HackTricks Automatic Commands

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks C

Documented artifact:
Protocol_Name: Web    #Protocol Abbreviation if there is one.
Port_Number:  80,443     #Comma separated if there is more than one.
Protocol_Description: Web         #Protocol Abbreviation Spelled out

Entry_1:
  Name: Notes
  Description: Notes for Web
  Note: |
    https://book.hacktricks.xyz/pentesting/pentesting-web

Entry_2:
  Name: Quick Web Scan
  Description: Nikto and GoBuster
  Command: nikto -host {Web_Proto}://{IP}:{Web_Port} &&&& gobuster dir -w {Small_Dirlist} -u {Web_Proto}://{IP}:{Web_Port} && gobuster dir -w {Big_Dirlist} -u {Web_Proto}://{IP}:{Web_Port}

Entry_3:
  Name: Nikto
  Description: Basic Site Info via Nikto
  Command: nikto -host {Web_Proto}://{IP}:{Web_Port}

Entry_4:
  Name: WhatWeb
  Description: General purpose auto scanner
  Command: whatweb -a 4 {IP}

Entry_5:
  Name: Directory Brute Force Non-Recursive
  Description:  Non-Recursive Directory Brute Force
  Command: gobuster dir -w {Big_Dirlist} -u {Web_Proto}://{IP}:{Web_Port}

En

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-web/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
