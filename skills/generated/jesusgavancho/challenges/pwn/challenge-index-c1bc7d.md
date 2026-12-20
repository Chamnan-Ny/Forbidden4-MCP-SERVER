---
id: challenge-index-c1bc7d
name: index (f09d1f)
description: The zone transfer is the process of copying the zone file on a primary DNS server to a secondary DNS server.
category: pwn
triggers: [index, general, unknown]
tools: [nmap, file, dig]
artifacts: [.txt, .conf]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-18cec457a2bc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# index

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-18cec457a2bc.json` (`TECH-464FDB86445086AD`)
**Source validation:** `imported`

## When to use

- index
- general
- Unknown

## Steps

### 1. Subdomain Discovery

Reference: Hackviser

```bash
dnsenum --dnsserver  -f wordlist.txt example.com

# Do not scrape from Google search
# -p: The number of google search pages
# -s: The maximum number of subdomains that will be scraped from Google
dnsenum --dnsserver  --enum -p 0 -s 0 -f wordlist.txt example.com
```

### 2. Zone Transfer

The zone transfer is the process of copying the zone file on a primary DNS server to a secondary DNS server.

```bash
# axfr: Check if the Full Zone Transfer (AXFR) is available
dig @ AXFR
dig example.com @ AXFR
dig example.com @example.com AXFR
dig  @ AXFR
```

### 3. BIND

BIND is the most commonly used DNS server.

```bash
# BIND version
dig @ chaos txt version.bind
```

### 4. Update DNS Zone

If we found the secret key such like below, we can update DNS zone. To update, run the following command using the key.

```bash
# /etc/bind/named.conf

key "rndc-key" {
    algorithm hmac-sha256;
    secret "zBatC828gunRa...bA=";
};
```

### 5. Update DNS Zone (command 2)

If we found the secret key such like below, we can update DNS zone. To update, run the following command using the key.

```bash
# -d: Debug mode
# -y: Set the literal TSIG (Transaction Signature) authentication key.
nsupdate -d -y hmac-sha256:rndc-key:zBatC828gunRa...bA=
Creating key...
namefromtext
keycreate
# Enter target domain
server example.com
# Enter the new record
# 86400: The TTL (Time-To-Live) for the DNS record. Set 86400 seconds (24 hours) here.
# IN: Internet
# A: A record
# {target_ip}: Set your local ip address
update add sub.example.com 86400 IN A {target_ip}
send
Reply from SOA query:

...
```

### 6. Resolve Domains and IP Addresses in /etc/hosts

Edit /etc/hosts file as root to add custom domains. If you want to force the system to reflect the changes, restart hostnamed.

```bash
127.0.0.1  localhost

# Add the custom domain
{target_ip}  vulnerable.com sub.vulnerable.com
{target_ip}  vulnerable2.com
```

### 7. Resolve Domains and IP Addresses in /etc/hosts (command 2)

Edit /etc/hosts file as root to add custom domains. If you want to force the system to reflect the changes, restart hostnamed.

```bash
sudo systemctl restart systemd-hostnamed
```

### 8. Cloudflare Nameservers

If you want to force the system to reflect the changes, restart resolved.

```bash
nameserver {target_ip}
```

### 9. Cloudflare Nameservers (command 2)

If you want to force the system to reflect the changes, restart resolved.

```bash
sudo systemctl restart systemd-resolved.service
```

### 10. Flush the DNS Cache

Clear IP addresses or DNS records from caches. Check DNS caches are actually flushed

```bash
sudo resolvectl flush-caches
# or
sudo systemd-resolve --flush-cache
```

### 11. Flush the DNS Cache (command 2)

Clear IP addresses or DNS records from caches. Check DNS caches are actually flushed

```bash
sudo resolvectl statistics
# or
sudo systemd-resolve --statistics
```

## Placeholders to review

`AXFR`, `BIND`, `TSIG`, `TTL`, `SOA`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
