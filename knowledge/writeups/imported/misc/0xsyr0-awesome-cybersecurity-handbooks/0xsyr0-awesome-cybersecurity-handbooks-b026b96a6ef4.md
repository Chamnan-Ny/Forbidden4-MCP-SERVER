# Sniffing & Spoofing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A5B5219C242AE70`
> Repository: 0xsyr0/Awesome-Cybersecurity-Handbooks
> Original path: handbooks/09_sniffing_&_spoofing.md
> Source: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/09_sniffing_&_spoofing.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

DNSChef DNSChef (NG) FakeDns fakessh Hak5 LAN Turtle mitmproxy PyWSUS Responder SSH-MITM tshark wsuks

## Concept

DNSChef DNSChef (NG) FakeDns fakessh Hak5 LAN Turtle mitmproxy PyWSUS Responder SSH-MITM tshark wsuks

## Objective

Reproduce the documented solution for Sniffing & Spoofing and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- dnschef.ini
- Start DNSChef using the Configuration File
- Using bloodhound-python with DNSChef
- Installation

## Tools

wget, socat, python, file, tshark, openssl, git, bloodhound, responder, nslookup

## Phases

### analysis: dnschef.ini

Perform the documented dnschef.ini step.

**Expected:** [A]     # Queries for IPv4 address records
*.thesprawl.org={target_ip}

[AAAA]  # Queries for IPv6 address records
*.thesprawl.org=2001:db8::1

[MX]    # Queries for mail server records
*.thesprawl.org=mail.fake.com

[NS]    # Queries for mail server records
*.thesprawl.org=ns.fake.com

[CNAME] # Queries for alias records
*.thesprawl.org=www.fake.com

[TXT]   # Queries for text records
*.thesprawl.org=fake message

[PTR]
*.2.0.192.in-addr.arpa=fake.com

[SOA]
; FORMAT: mname rname t1 t2 t3 t4 t5
*.thesprawl.org=ns.fake.com. hostmaster.fake.com. 1 10800 3600 604800 3600

[NAPTR]
; FORMAT: order preference flags service regexp replacement
*.thesprawl.org=100 10 U E2U+sip !^.*$!sip:customer-service@fake.com! .

[SRV]
; FORMAT: priority weight port target
*.*.thesprawl.org=0 5 5060 sipserver.fake.com

[DNSKEY]
; FORMAT: flags protocol algorithm base64(key)
*.thesprawl.org=256 3 5 AQPSKmynfzW4kyBv015MUG2DeIQ3Cbl+BBZH4b/0PY1kxkmvHjcZc8nokfzj31GajIQKY+5CptLr3buXA10hWqTkF7H6RfoRqXQeogmMHfpftf6zM

### analysis: Start DNSChef using the Configuration File

or

```bash
dnschef --interface  --port 53 --tcp --file dnschef.ini
```

**Expected:** $ sudo dnschef --file dnschef.ini

### analysis: Using bloodhound-python with DNSChef

Perform the documented Using bloodhound-python with DNSChef step.

```bash
proxychains bloodhound-python -u '' -p '' -d '' -dc '' -ns '' -c all --zip --dns-tcp --dns-timeout 30
proxychains bloodhound-python -u '' -p '' -d '' -dc '' -ns '' -c all --zip --dns-tcp --dns-timeout 300 --disable-pooling -w 1
```

### analysis: Installation

Perform the documented Installation step.

**Expected:** $ pipx install dnschef-ng

### analysis: Common Commands

Perform the documented Common Commands step.

```bash
dnschef-ng -6
dnschef-ng --fakeip 127.0.0.1 -q
dnschef-ng --fakeip 127.0.0.1 --fakeipv6 ::1 -q
dnschef-ng --fakeip 127.0.0.1 --fakeipv6 ::1 --fakemail mail. --fakealias www. --fakens ns. -q
```

### analysis: dnschef.toml

Perform the documented dnschef.toml step.

**Expected:** [A]
""=""

[NS]
"*."=""

[PTR]
"*.1.1.192.in-addr.arpa"=""

### analysis: Start DNSChef (NG) using Definitions File

Perform the documented Start DNSChef (NG) using Definitions File step.

**Expected:** $ dnschef-ng --file dnschef.toml -q

### analysis: File Staging

Perform the documented File Staging step.

**Expected:** [A]
"*." = { file = "/PATH/TO/FILE/", chunk_size = 4 }

[AAAA]
"*." = { file = "/PATH/TO/FILE/", chunk_size = 16 }

[TXT]
"ns*." = { file = "/PATH/TO/FILE/", chunk_size = 189, response_format = "{prefix}test-{chunk}", response_prefix_pool = ["atlassian-domain-verification=", "onetrust-domain-verification=", "docusign=" ] }

### exploitation: DNS Rebind Attack

Perform the documented DNS Rebind Attack step.

```bash
cat fake.conf
A  127.0.0.1 1%
```

### analysis: Start the Server

Perform the documented Start the Server step.

```bash
sudo python3 fakedns.py -c fake.conf --rebind
```

### analysis: Test

Perform the documented Test step.

```bash
nslookup > server 
Default server: 
Address: #53

Server:         
Address:        #53

Name:   
Address: 127.0.0.1
*## server can't find : NXDOMAIN

Server:         
Address:        #53

Name:   
Address: 
*## server can't find : NXDOMAIN
>
```

### analysis: fakessh

https://github.com/fffaraz/fakessh

```bash
go install github.com/fffaraz/fakessh@latest
sudo setcap 'cap_net_bind_service=+ep' ~/go/bin/fakessh
./fakessh
```

## Source

- Repository: `0xsyr0/Awesome-Cybersecurity-Handbooks`
- Path: `handbooks/09_sniffing_&_spoofing.md`
- Commit: `c5672bdd871a4f128abb237eaf677770874d5651`
- URL: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/09_sniffing_&_spoofing.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
