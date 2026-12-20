# 43 - Pentesting WHOIS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A5EFB6D08EB077DE`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/43-pentesting-whois.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/43-pentesting-whois.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `domain_investigation`
**Platform:** Unknown
**Difficulty:** 

## Description

The WHOIS protocol serves as a standard method for inquiring about the registrants or holders of various Internet resources through specific databases. These resources encompass domain names, blocks of IP addresses, and autonomous systems, among others. Beyond these, the protocol finds application in accessing a broader spectrum of information. Default port: 43

## Concept

The WHOIS protocol serves as a standard method for inquiring about the registrants or holders of various Internet resources through specific databases. These resources encompass domain names, blocks of IP addresses, and autonomous systems, among others. Beyond these, the protocol finds application in accessing a broader spectrum of information. Default port: 43

## Objective

Reproduce the documented solution for 43 - Pentesting WHOIS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Enumerate
- HackTricks Automatic Commands

## Tools

netcat, whois

## Phases

### analysis: Basic Information

The WHOIS protocol serves as a standard method for inquiring about the registrants or holders of various Internet resources through specific databases. These resources encompass domain names, blocks of IP addresses, and autonomous systems, among others. Beyond these, the protocol finds application in accessing a broader spectrum of information. Default port: 43

**Expected:** PORT   STATE  SERVICE
43/tcp open   whois?

### enumeration: Enumerate

Get all the information that a whois service has about a domain: Notice than sometimes when requesting for some information to a WHOIS service the database being used appears in the response: Also, the WHOIS service always needs to use a database to store and extract the information. So, a possible SQLInjection could be present when querying the database from some information provided by the user. For example doing: whois -h {target_ip} -p 43 "a') or 1=1#" you could be able to extract all the i

```bash
whois -h  -p  "domain.tld"
echo "domain.ltd" | nc -vn
```

### analysis: HackTricks Automatic Commands

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks C

Documented artifact:
Protocol_Name: WHOIS    #Protocol Abbreviation if there is one.
Port_Number:  43     #Comma separated if there is more than one.
Protocol_Description: WHOIS         #Protocol Abbreviation Spelled out

Entry_1:
  Name: Notes
  Description: Notes for WHOIS
  Note: |
    The WHOIS protocol serves as a standard method for inquiring about the registrants or holders of various Internet resources through specific databases. These resources encompass domain names, blocks of IP addresses, and autonomous systems, among others. Beyond these, the protocol finds application in accessing a broader spectrum of information. 

    https://book.hacktricks.xyz/pentesting/pentesting-smtp

Entry_2:
  Name: Banner Grab
  Description: Grab WHOIS Banner
  Command: whois -h {IP} -p 43 {Domain_Name} && echo {Domain_Name} | nc -vn {IP} 43

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/43-pentesting-whois.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/43-pentesting-whois.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
