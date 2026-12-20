# Uncovering CloudFlare

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC47D128EF271CC1`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-web/uncovering-cloudflare.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/uncovering-cloudflare.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

You can use some service that gives you the historical DNS records of the domain. Maybe the web page is running on an IP address used before. Same could be achieve checking historical SSL certificates that could be pointing to the origin IP address. Check also DNS records of other subdomains pointing directly to IPs, as it's possible that other subdomains are pointing to the same server (maybe to offer FTP, mail or any other service). If you find a SSRF inside the web application you can abuse it to obtain the IP address of the server. Search a unique string of the web page in browsers such as shodan (and maybe google and similar?). Maybe you can find an IP address with that content. In a si

## Concept

You can use some service that gives you the historical DNS records of the domain. Maybe the web page is running on an IP address used before. Same could be achieve checking historical SSL certificates that could be pointing to the origin IP address. Check also DNS records of other subdomains pointing directly to IPs, as it's possible that other subdomains are pointing to the same server (maybe to offer FTP, mail or any other service). If you find a SSRF inside the web application you can abuse it to obtain the IP address of the server. Search a unique string of the web page in browsers such as shodan (and maybe google and similar?). Maybe you can find an IP address with that content. In a si

## Objective

Reproduce the documented solution for Uncovering CloudFlare and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- You can use some service that gives you the historical DNS records of the domain. Maybe the web page is running on an IP address used before.
- Same could be achieve checking historical SSL certificates that could be pointing to the origin IP address.
- Check also DNS records of other subdomains pointing directly to IPs, as it's possible that other subdomains are pointing to the same server (maybe to offer FTP, mail or any other s
- If you find a SSRF inside the web application you can abuse it to obtain the IP address of the server.
- Search a unique string of the web page in browsers such as shodan (and maybe google and similar?). Maybe you can find an IP address with that content.
- In a similar way instead of looking for a uniq string you could search for the favicon icon with the tool: https://github.com/karma9874/CloudFlare-IP or with https://github.com/pie
- This won't work be very frequently because the server must send the same response when it's accessed by the IP address, but you never know.

## Tools

curl, python

## Phases

### analysis: Tools to uncover Cloudflare

Search for the domain inside http://www.crimeflare.org:82/cfs.html or https://crimeflare.herokuapp.com. Or use the tool CloudPeler (which uses that API) Search for the domain in https://leaked.site/index.php?resolver/cloudflare.0/ CloudFlair is a tool that will search using Censys certificates that contains the domain name, then it will search for IPv4s inside those certificates and finally it will try to access the web page in those IPs. CloakQuest3r: CloakQuest3r is a powerful Python tool meti

```bash
# You can check if the tool is working with
prips {target_ip}/30 | hakoriginfinder -h one.one.one.one

# If you know the company is using AWS you could use the previous tool to search the
## web page inside the EC2 IPs
DOMAIN=something.com
WIDE_REGION=us
for ir in `curl https://ip-ranges.amazonaws.com/ip-ranges.json | jq -r '.prefixes[] | select(.service=="EC2") | select(.region|test("^us")) | .ip_prefix'`; do
    echo "Checking $ir"
    prips $ir | hakoriginfinder -h "$DOMAIN"
done
```

### analysis: Uncovering Cloudflare from Cloud infrastructure

Note that even if this was done for AWS machines, it could be done for any other cloud provider. For a better description of this process check: {% embed url="https://trickest.com/blog/cloudflare-bypass-discover-ip-addresses-aws/?utm_campaign=hacktrics&utm_medium=banner&utm_source=hacktricks" %}

```bash
# Find open ports
sudo masscan --max-rate 10000 -p80,443 $(curl -s https://ip-ranges.amazonaws.com/ip-ranges.json | jq -r '.prefixes[] | select(.service=="EC2") | .ip_prefix' | tr '\n' ' ') | grep "open"  > all_open.txt
# Format results
cat all_open.txt | sed 's,.*port \(.*\)/tcp on \(.*\),\2:\1,' | tr -d " " > all_open_formated.txt
# Search actual web pages
httpx -silent -threads 200 -l all_open_formated.txt -random-agent -follow-redirects -json -no-color -o webs.json
# Format web results and remove eternal redirects
cat webs.json | jq -r "select((.failed==false) and (.chain_status_codes | length)  aws_webs.json

# Search via Host header
httpx -json -no-color -list aws_webs.json -header Host: cloudflare.malwareworld.com -threads 250 -random-agent -follow-redirects -o web_checks.json
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-web/uncovering-cloudflare.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/uncovering-cloudflare.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
