# Masterminds

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BB14CEFCF9DCDA9F`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Masterminds.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Masterminds.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Practice analyzing malicious traffic using Brim.

## Concept

Practice analyzing malicious traffic using Brim.

## Objective

Reproduce the documented solution for Masterminds and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- [Infection 1]
- [Infection 2]
- [Infection 3]

## Tools

file

## Phases

### analysis: [Infection 1]

Start by loading the Infection1 packet capture in Brim to investigate the compromise event for the first machine. All the PCAPs can be found here: /home/ubuntu/Desktop/PCAPs Note: For questions that require multiple answers, please separate the answers with a comma. Answer the questions below Provide the victim's IP address. {target_ip}* The victim attempted to make HTTP connections to two suspicious domains with the status '404 Not Found'. Provide the hosts/domains requested. cambiasuhistori

Documented artifact:
using brim

suricata alert "Trojan was detected"
filter: {target_ip} status_code==404

host: cambiasuhistoria.growlab.es, www.letscompareonline.com

filter: {target_ip} response_body_len==1309

host: ww25.gocphongthe.com && id.resp_h: {target_ip}

filter: dns query=="CAB.MYKFN.COM" 
6 + 1 = 7

filter: bhaktivrind.com
uri: /cgi-bin/JBbb8/

filter: _path=="http" host=="hdmilg.xyz" 
id.resp_h: {target_ip} && host: hdmilg.xyz && uri: /catzx.exe

https://malware.me/report/15424
md5: 5b86fcaf5ab130c47731cc168a2ca852
https://www.virustotal.com/gui/file/0aae44ceb97790a03f1093278faeb08fbdfbef70ba53d6516428c10644d64132

I was wrong, I thought from the filename catzx.exe NanoCore (second question)

https://www.virustotal.com/gui/domain/cambiasuhistoria.growlab.es/community
Emotet

#emotet  
This IOC was found in a paste: https://pastebin.com/aZPxxwcr with the title "Weekend Emotet IoCs and Notes for 2021/01/22-24" by jroosen

https://news.sophos.com/en-us/2019/03/05/emotet-101

### analysis: [Infection 2]

Please, navigate to the Infection2 packet capture in Brim to investigate the compromise event for the second machine. Note: For questions that require multiple answers, please separate the answers with a comma. Answer the questions below Provide the IP address of the victim machine. {target_ip}* Provide the IP address the victim made the POST connections to. {target_ip}* How many POST connections were made to the IP address in the previous question? 3* Provide the domain where the binary wa

Documented artifact:
using brim

filter: event_type=="alert" | alerts := union(alert.category) by src_ip, dest_ip

src_ip: {target_ip}

filter: {target_ip} method=="POST"

3 connections via POST

id.resp_h: {target_ip}

filter: _path=="dns" | count() by query | sort -r

filter: hypercustom.top

id.resp_h: {target_ip} && method: GET && host: hypercustom.top && uri: /jollion/apines.exe

https://urlhaus.abuse.ch/browse.php?search=hypercustom.top

https://infosecwriteups.com/redline-stealer-malware-static-analysis-69367b37a146

### analysis: [Infection 3]

Please, load the Infection3 packet capture in Brim to investigate the compromise event for the third machine. Note: For questions that require multiple answers, please separate the answers with a comma. Answer the questions below Provide the IP address of the victim machine. {target_ip}* Provide three C2 domains from which the binaries were downloaded (starting from the earliest to the latest in the timestamp) Start from the bottom of the output and work your way up or use '| sort ts'. xfhoah

**Expected:** using brim

filter: event_type=="alert" | alerts := union(alert.category) by src_ip, dest_ip

	src_ip: {target_ip}

filter: _path=="http" | cut id.orig_h, id.resp_h, id.resp_p, method,host, uri | uniq -c

xfhoahegue.ru, afhoahegue.ru, efhoahegue.ru
id.resp_h: {target_ip}, {target_ip}, {target_ip}

filter: dns {target_ip}

2 queries

filter: {target_ip} method=="GET" uri!="/s/VNEW=1"

5 executables 

user_agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.9; rv:25.0) Gecko/20100101 Firefox/25.0

filter: _path=="dns" | count() 

986

https://www.virustotal.com/gui/domain/xfhoahegue.ru/details

[Phorphiex/Trik Botnet Campaign Leads to Multiple Infections]

https://appriver.com/blog/phorphiextrik-botnet-campaign-leads-to-multiple-infections-ransomware-banking-trojan-cryptojacking

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Masterminds.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Masterminds.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
