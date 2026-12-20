---
id: challenge-external-recon-methodology-e41f23
name: External Recon Methodology
description: So you were said that everything belonging to some company is inside the scope, and you want to figure out what this company actually owns. The goal of this phase is to obtain all the companies owned by the main company and then all the assets of these companies. To do so, we are going to: 1. Find the acquisitions of the main company, this will give us the companies inside the scope. 2. Find the ASN (if any) of each company, this will give us the IP ranges owned by each company 3. Use reverse whois lookups to search for other entries (organisation names, domains...) related to the first one (t
category: osint
triggers: [external recon methodology, username_investigation, unknown, external, recon, methodology]
tools: [nmap, gobuster, ffuf, curl, python, strings, file, subfinder, amass, whois, theharvester]
artifacts: [.txt, .zip]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-c9146ebe20df
source_type: challenge
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# External Recon Methodology

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-c9146ebe20df.json` (`TECH-876ADB8721876F67`)
**Source validation:** `imported`

## When to use

- External Recon Methodology
- username_investigation
- Unknown

## Steps

### 1. **ASNs**

An autonomous system number (ASN) is a unique number assigned to an autonomous system (AS) by the Internet Assigned Numbers Authority (IANA).\ An AS consists of blocks of IP addresses which have a distinctly defined policy for accessing external networks and are administered by a single organisation but may be made up of several operators. It's interesting to find if the company have assigned any ASN to find its IP ranges. It will be interested to perform a vulnerability test against all the hos

```bash
#You can try "automate" this with amass, but it's not very recommended
amass intel -org tesla
amass intel -asn 8911,50313,394161
```

**Expected:** bbot -t tesla.com -f subdomain-enum ... [INFO] bbot.modules.asn: +----------+---------------------+--------------+----------------+----------------------------+-----------+ [INFO] bbot.modules.asn: | AS394161 | {target_ip}/24 | 5 | TESLA | Tesla Motors, Inc. | US | [INFO] bbot.modules.asn: +----------+---------------------+--------------+----------------+----------------------------+-----------+ [INFO] bbot.modules.asn: | AS16509 | {target_ip}/15 | 4 | AMAZON-02 | Amazon.com, Inc. | US | [INFO] 

### 2. **Reverse DNS**

As you have found all the IP ranges of the domains you could try to perform reverse dns lookups on those IPs to find more domains inside the scope. Try to use some dns server of the victim or some well-known dns server ({target_ip}, {target_ip}) For this to work, the administrator has to enable manually the PTR.\ You can also use a online tool for this info: http://ptrarchive.com/

```bash
dnsrecon -r  -n    #DNS reverse of all of the addresses
dnsrecon -d facebook.com -r {target_ip}/24 #Using facebooks dns
dnsrecon -r {target_ip}/24 -n {target_ip} #Using cloudflares dns
dnsrecon -r {target_ip}/24 -n {target_ip} #Using google dns
```

### 3. **Favicon**

Did you know that we can find related domains and sub domains to our target by looking for the same favicon icon hash? This is exactly what favihash.py tool made by @m4ll0k2 does. Here’s how to use it: Simply said, favihash will allow us to discover domains that have the same favicon icon hash as our target. Moreover, you can also search technologies using the favicon hash as explained in this blog post. That means that if you know the hash of the favicon of a vulnerable version of a web tech yo

```bash
cat my_targets.txt | xargs -I %% bash -c 'echo "http://%%/favicon.ico"' > targets.txt
python3 favihash.py -f https://target/favicon.ico -t targets.txt -s
```

### 4. **Favicon** (command 2)

Did you know that we can find related domains and sub domains to our target by looking for the same favicon icon hash? This is exactly what favihash.py tool made by @m4ll0k2 does. Here’s how to use it: Simply said, favihash will allow us to discover domains that have the same favicon icon hash as our target. Moreover, you can also search technologies using the favicon hash as explained in this blog post. That means that if you know the hash of the favicon of a vulnerable version of a web tech yo

```bash
shodan search org:"Target" http.favicon.hash:116323821 --fields ip_str,port --separator " " | awk '{print $1":"$2}'
```

### 5. **Favicon** (command 3)

Did you know that we can find related domains and sub domains to our target by looking for the same favicon icon hash? This is exactly what favihash.py tool made by @m4ll0k2 does. Here’s how to use it: Simply said, favihash will allow us to discover domains that have the same favicon icon hash as our target. Moreover, you can also search technologies using the favicon hash as explained in this blog post. That means that if you know the hash of the favicon of a vulnerable version of a web tech yo

```python
import mmh3
import requests
import codecs

def fav_hash(url):
    response = requests.get(url)
    favicon = codecs.encode(response.content,"base64")
    fhash = mmh3.hash(favicon)
    print(f"{url} : {fhash}")
    return fhash
```

### 6. **CRT Time**

It's common to have a cron job such as to renew the all the domain certificates on the server. This means that even if the CA used for this doesn't set the time it was generated in the Validity time, it's possible to find domains belonging to the same company in the certificate transparency logs.\ Check out this writeup for more information.

```bash
# /etc/crontab
37 13 */10 * * certbot renew --post-hook "systemctl reload nginx"
```

### 7. **DNS**

Let's try to get subdomains from the DNS records. We should also try for Zone Transfer (If vulnerable, you should report it).

```bash
dnsrecon -a -d tesla.com
```

### 8. **OSINT**

The fastest way to obtain a lot of subdomains is search in external sources. The most used tools are the following ones (for better results configure the API keys): BBOT Amass subfinder findomain OneForAll assetfinder Sudomy vita theHarvester There are other interesting tools/APIs that even if not directly specialised in finding subdomains could be useful to find subdomains, like: Crobat: Uses the API https://sonar.omnisint.io to obtain subdomains JLDC free API RapidDNS free API https://crt.sh/

```bash
# subdomains
bbot -t tesla.com -f subdomain-enum

# subdomains (passive only)
bbot -t tesla.com -f subdomain-enum -rf passive

# subdomains + port scan + web screenshots
bbot -t tesla.com -f subdomain-enum -m naabu gowitness -n my_scan -o .
```

**Expected:** vita -d tesla.com

### 9. **OSINT** (command 2)

The fastest way to obtain a lot of subdomains is search in external sources. The most used tools are the following ones (for better results configure the API keys): BBOT Amass subfinder findomain OneForAll assetfinder Sudomy vita theHarvester There are other interesting tools/APIs that even if not directly specialised in finding subdomains could be useful to find subdomains, like: Crobat: Uses the API https://sonar.omnisint.io to obtain subdomains JLDC free API RapidDNS free API https://crt.sh/

```bash
amass enum [-active] [-ip] -d tesla.com
amass enum -d tesla.com | grep tesla.com # To just list subdomains
```

**Expected:** vita -d tesla.com

### 10. **OSINT** (command 3)

The fastest way to obtain a lot of subdomains is search in external sources. The most used tools are the following ones (for better results configure the API keys): BBOT Amass subfinder findomain OneForAll assetfinder Sudomy vita theHarvester There are other interesting tools/APIs that even if not directly specialised in finding subdomains could be useful to find subdomains, like: Crobat: Uses the API https://sonar.omnisint.io to obtain subdomains JLDC free API RapidDNS free API https://crt.sh/

```bash
# Subfinder, use -silent to only have subdomains in the output
./subfinder-linux-amd64 -d tesla.com [-silent]
```

**Expected:** vita -d tesla.com

### 11. **DNS Brute force**

Let's try to find new subdomains brute-forcing DNS servers using possible subdomain names. For this action you will need some common subdomains wordlists like: https://gist.github.com/jhaddix/86a06c5dc309d08580a018c66354a056 https://wordlists-cdn.assetnote.io/data/manual/best-dns-wordlist.txt https://localdomain.pw/subdomain-bruteforce-list/all.txt.zip https://github.com/pentester-io/commonspeak https://github.com/danielmiessler/SecLists/tree/master/Discovery/DNS And also IPs of good DNS resolve

```bash
sed 's/$/.domain.com/' subdomains.txt > bf-subdomains.txt
./massdns -r resolvers.txt -w /tmp/results.txt bf-subdomains.txt
grep -E "tesla.com. [0-9]+ IN A .+" /tmp/results.txt
```

**Expected:** shuffledns -d example.com -list example-subdomains.txt -r resolvers.txt ... puredns bruteforce all.txt domain.com ... aiodnsbrute -r resolvers -w wordlist.txt -vv -t 1024 domain.com

### 12. **DNS Brute force** (command 2)

Let's try to find new subdomains brute-forcing DNS servers using possible subdomain names. For this action you will need some common subdomains wordlists like: https://gist.github.com/jhaddix/86a06c5dc309d08580a018c66354a056 https://wordlists-cdn.assetnote.io/data/manual/best-dns-wordlist.txt https://localdomain.pw/subdomain-bruteforce-list/all.txt.zip https://github.com/pentester-io/commonspeak https://github.com/danielmiessler/SecLists/tree/master/Discovery/DNS And also IPs of good DNS resolve

```bash
gobuster dns -d mysite.com -t 50 -w subdomains.txt
```

**Expected:** shuffledns -d example.com -list example-subdomains.txt -r resolvers.txt ... puredns bruteforce all.txt domain.com ... aiodnsbrute -r resolvers -w wordlist.txt -vv -t 1024 domain.com

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
