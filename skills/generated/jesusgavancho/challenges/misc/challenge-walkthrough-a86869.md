---
id: challenge-walkthrough-a86869
name: Walkthrough (a95eb2)
description: 1.Recon page check port 80 The index page seems like nothing useful So I would continue enumerating the web-contents. Then we can enumerate all of the databases http://{target_ip}:9200/bank/_search?size=1000 Then we can use ssh to login with user security 2, shell as root I would Port forwarding to our local machine: Service Kibana was opened here and by enumerating, we can find the version Version: 6.4.2 from Management label. By searching them, we can found CVE-2018-17246 - Kibana LFI < 6.4.3 & 5.6.13 https://github.com/mpgn/CVE-2018-17246.git Then we get the shell of kibana uid=994(kibana) 
category: misc
triggers: [walkthrough, encoding, ctf 11]
tools: [gobuster, curl, strings, file, git]
artifacts: [.jpg]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-3aa7c2ec6a99
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-3aa7c2ec6a99.json` (`TECH-768288DA194573A1`)
**Source validation:** `imported`

## When to use

- Walkthrough
- encoding
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 7.4 (protocol 2.0) | ssh-hostkey: | 2048 2a:8d:e2:92:8b:14:b6:3f:e4:2f:3a:47:43:23:8b:2b (RSA) | 256 e7:5a:3a:97:8e:8e:72:87:69:a3:0d:d1:00:bc:1f:09 (ECDSA) |_ 256 01:d2:59:b2:66:0a:97:49:20:5f:1c:84:eb:81:ed:95 (ED25519) 80/tcp open http nginx 1.12.2 |_http-server-header: nginx/1.12.2 |_http-title: Site doesn't have a title (text/html). 9200/tcp open http nginx 1.12.2 |_http-title: Site doesn't have a title (application/json; charset=UTF-8). |_

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** root@kali# gobuster dir -u http://{target_ip} -w /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt -t 50 =============================================================== Gobuster v3.0.1 by OJ Reeves (@TheColonial) & Christian Mehlmauer (@_FireFart_) =============================================================== [+] Url: http://{target_ip} [+] Threads: 50 [+] Wordlist: /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt [+] Status codes: 200,204,301,302,307,401,403 [+] User Agen

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
strings -n 20 needle.jpg
%&'()*456789:CDEFGHIJSTUVWXYZcdefghijstuvwxyz
&'()*56789:CDEFGHIJSTUVWXYZcdefghijstuvwxyz
bGEgYWd1amEgZW4gZWwgcGFqYXIgZXMgImNsYXZlIg==

strings -n 20 needle.jpg | tail -1 | base64 -d
la aguja en el pajar es "clave"
```

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: { "name" : "iQEYHgS", "cluster_name" : "elasticsearch", "cluster_uuid" : "pjrX7V_gSFmJY-DxP4tCQg", "version" : { "number" : "6.4.2", "build_flavor" : "default", "build_type" : "rpm", "build_hash" : "04711c2", "build_date" : "2018-09-26T13:34:09.098244Z", "build_snapshot" : false, "lucene_version" : "7.4.0", "minimum_wire_compatibility_version" : "5.6.0", "minimum_index_compatibility_version" : "5.0.0" }, "tagline" : "You Know, for Search" }

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** whatweb http://{target_ip}:9200/ http://{target_ip}:9200/ [200 OK] Country[RESERVED][ZZ], ElasticSearch[6.4.2], HTTPServer[nginx/1.12.2], IP[{target_ip}], nginx[1.12.2]

### 6. Documented command 6

Run the documented command 6 and inspect its output.

```bash
curl http://{target_ip}:9200/_cat/indices?v
health status index   uuid                   pri rep docs.count docs.deleted store.size pri.store.size
green  open   .kibana 6tjAYZrgQ5CwwR0g6VOoRg   1   0          1            0        4kb            4kb
yellow open   quotes  ZG2D1IqkQNiNZmi2HRImnQ   5   1        253            0    262.7kb        262.7kb
yellow open   bank    eSVpNfCfREyYoVigNWcrMw   5   1       1000            0    483.2kb        483.2kb
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
