---
id: challenge-masterminds-70f3a0
name: Masterminds
description: Practice analyzing malicious traffic using Brim.
category: forensics
triggers: [masterminds, network_forensics, unknown]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-65e5e2630571
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Masterminds

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-65e5e2630571.json` (`TECH-BB14CEFCF9DCDA9F`)
**Source validation:** `imported`

## When to use

- Masterminds
- network_forensics
- Unknown

## Steps

### 1. [Infection 1]

Start by loading the Infection1 packet capture in Brim to investigate the compromise event for the first machine. All the PCAPs can be found here: /home/ubuntu/Desktop/PCAPs Note: For questions that require multiple answers, please separate the answers with a comma. Answer the questions below Provide the victim's IP address. {target_ip}* The victim attempted to make HTTP connections to two suspicious domains with the status '404 Not Found'. Provide the hosts/domains requested. cambiasuhistori Documented artifact: using brim suricata alert "Trojan was detected" filter: {target_ip} status_code==404 host: cambiasuhistoria.growlab.es, www.letscompareonline.com filter: {target_ip} response_body_len==1309 host: ww25.gocphongthe.com && id.resp_h: {target_ip} filter: dns query=="CAB.MYKFN.COM" 6 + 1 = 7 filter: bhaktivrind.com uri: /cgi-bin/JBbb8/ filter: _path=="http" host=="hdmilg.xyz" id.resp_h: {target_ip} && host: hdmilg.xyz && uri: /catzx.exe https://malware.me/report/15424 md5: 5b86fcaf

### 2. [Infection 2]

Please, navigate to the Infection2 packet capture in Brim to investigate the compromise event for the second machine. Note: For questions that require multiple answers, please separate the answers with a comma. Answer the questions below Provide the IP address of the victim machine. {target_ip}* Provide the IP address the victim made the POST connections to. {target_ip}* How many POST connections were made to the IP address in the previous question? 3* Provide the domain where the binary wa Documented artifact: using brim filter: event_type=="alert" | alerts := union(alert.category) by src_ip, dest_ip src_ip: {target_ip} filter: {target_ip} method=="POST" 3 connections via POST id.resp_h: {target_ip} filter: _path=="dns" | count() by query | sort -r filter: hypercustom.top id.resp_h: {target_ip} && method: GET && host: hypercustom.top && uri: /jollion/apines.exe https://urlhaus.abuse.ch/browse.php?search=hypercustom.top https://infosecwriteups.com/redline-stealer-malware-static-analysi

### 3. [Infection 3]

Please, load the Infection3 packet capture in Brim to investigate the compromise event for the third machine. Note: For questions that require multiple answers, please separate the answers with a comma. Answer the questions below Provide the IP address of the victim machine. {target_ip}* Provide three C2 domains from which the binaries were downloaded (starting from the earliest to the latest in the timestamp) Start from the bottom of the output and work your way up or use '| sort ts'. xfhoah

**Expected:** using brim filter: event_type=="alert" | alerts := union(alert.category) by src_ip, dest_ip src_ip: {target_ip} filter: _path=="http" | cut id.orig_h, id.resp_h, id.resp_p, method,host, uri | uniq -c xfhoahegue.ru, afhoahegue.ru, efhoahegue.ru id.resp_h: {target_ip}, {target_ip}, {target_ip} filter: dns {target_ip} 2 queries filter: {target_ip} method=="GET" uri!="/s/VNEW=1" 5 executables user_agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.9; rv:25.0) Gecko/20100101 Firefox/25.0 filter: _path=

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
