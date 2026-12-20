# 3299 pentesting saprouter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-52A0298AD2648F3A`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/3299-pentesting-saprouter.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/3299-pentesting-saprouter.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. This is a summary of the post from https://blog.rapid7.com/2014/01/09/piercing-saprouter-with-metasploit/

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. This is a summary of the post from https://blog.rapid7.com/2014/01/09/piercing-saprouter-with-metasploit/

## Objective

Reproduce the documented solution for 3299 pentesting saprouter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understanding SAProuter Penetration with Metasploit

## Phases

### analysis: Understanding SAProuter Penetration with Metasploit

SAProuter acts as a reverse proxy for SAP systems, primarily to control access between the internet and internal SAP networks. It's commonly exposed to the internet by allowing TCP port 3299 through organizational firewalls. This setup makes SAProuter an attractive target for penetration testing because it might serve as a gateway to high-value internal networks. Scanning and Information Gathering Initially, a scan is performed to identify if a SAP router is running on a given IP using the sap_s

**Expected:** msf> use auxiliary/scanner/sap/sap_service_discovery
msf auxiliary(sap_service_discovery) > set RHOSTS {target_ip}
msf auxiliary(sap_service_discovery) > run
...
msf auxiliary(sap_router_info_request) > use auxiliary/scanner/sap/sap_router_info_request 
msf auxiliary(sap_router_info_request) > set RHOSTS {target_ip}
msf auxiliary(sap_router_info_request) > run
...
msf auxiliary(sap_router_portscanner) > set INSTANCES 00-50
msf auxiliary(sap_router_portscanner) > set PORTS 32NN
...
msf auxiliary(sap_router_portscanner) > set MODE TCP 
msf auxiliary(sap_router_portscanner) > set PORTS 80,32NN
...
msf auxiliary(sap_hostctrl_getcomputersystem) > set Proxies sapni:{target_ip}:3299
msf auxiliary(sap_hostctrl_getcomputersystem) > set RHOSTS {target_ip}
msf auxiliary(sap_hostctrl_getcomputersystem) > run

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/3299-pentesting-saprouter.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/3299-pentesting-saprouter.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
