---
id: challenge-subdomain-takeover-bbf761
name: subdomain takeover
description: First we need to enumerate subdomains. See Subdomain Discovery for doing that. Then we can httpx for checking HTTP response status for each subdomain.
category: pwn
triggers: [subdomain takeover, general, unknown, subdomain, takeover]
tools: [curl, dig]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-21576076d8c6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# subdomain takeover

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-21576076d8c6.json` (`TECH-B3548ECCD49AA140`)
**Source validation:** `imported`

## When to use

- subdomain takeover
- general
- Unknown

## Steps

### 1. httpx

https://github.com/projectdiscovery/httpx

```bash
# -title: Display page title
# -wc: Display response body word count
# -sc: Display response status-code
# -cl: Display response content-length
# -ct: Display response content-type
# -location: Display response redirect location
# -web-server: Display server name
# -asn: Display host ASN information
# -o: Output
cat domains.txt | httpx -title -wc -sc -cl -ct -location -web-server -asn -o alive-subdomains.txt

# Resume Scan (-resume)
# You can resume the scan using `resume.cfg`.
cat domains.txt | httpx -title -wc -sc -cl -ct -location -web-server -asn -o alive-subdomains.txt -resume resume.cfg
```

### 2. 1. Identify Misconfigurations for Subdomains

Check DNS records for identifying what’s on the destination of the subdomain. If the HEADER status is NXDOMAIN error in the result, subdomain takeover might be possible. Also we can try to access them with web browser or command-line:

```bash
dig sub.example.com ANY
dig sub.example.com CNAME
```

### 3. 1. Identify Misconfigurations for Subdomains (command 2)

Check DNS records for identifying what’s on the destination of the subdomain. If the HEADER status is NXDOMAIN error in the result, subdomain takeover might be possible. Also we can try to access them with web browser or command-line:

```bash
# -L: Follow redirect
# -v: Verbose mode
curl -Lv app.example.com
curl -v cloud.example.com
curl -v mail.example.com
```

### 4. NS Subdomain Takeover

It’s more dangerous If NS record is vulnerable because if the nameserver is taken over, an attacker can take full control of victim’s domains. To gather NS records for the target domain, use dig command. Next, check if the gathered domains can be purchased with domain name registrar like GoDaddy, NameCheap. For example, search abcde.org in the domain search page of NameCheap. If this domain can be purchased, attackers can buy this domain then take control the name resolution of a victim by creat

```bash
dig example.com +short NS

# Result examples
ns-100.abcde.org
ns-120.abcde.co.uk
```

## Placeholders to review

`ASN`, `ANY`, `CNAME`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
