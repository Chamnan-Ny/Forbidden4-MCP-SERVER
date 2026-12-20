# OSINT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D73C063F6EDC4963`
> Repository: ByamB4/Common-CTF-Challenges
> Original path: osint/README.md
> Source: https://github.com/ByamB4/Common-CTF-Challenges/blob/fa3d3f5fd43e723c163ef2fe568c6c724091745f/osint/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** Common CTF Challenges
**Difficulty:** 

## Description

Try username pivots first; many CTF personas reuse handles If email is available, pivot to breached data/metadata Keep an "all-in-one" framework handy for categories you forget Check EXIF data on images for GPS coordinates

## Concept

Try username pivots first; many CTF personas reuse handles If email is available, pivot to breached data/metadata Keep an "all-in-one" framework handy for categories you forget Check EXIF data on images for GPS coordinates

## Objective

Reproduce the documented solution for OSINT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Tools
- Email header analysis
- EXIF metadata
- Google Dorking

## Tools

curl, python, file, exiftool, subfinder, whois, dig, nslookup, sherlock

## Phases

### analysis: Tools

Sherlock - Hunt usernames across social networks WhatsMyName - Username enumeration Namechk - Check username availability

```bash
# Sherlock usage
python3 sherlock username

# Check specific sites
python3 sherlock username --site twitter --site github
```

### analysis: Email header analysis

Perform the documented Email header analysis step.

**Expected:** Received: from mail.example.com
X-Originating-IP: [{target_ip}]

### analysis: EXIF metadata

Perform the documented EXIF metadata step.

```bash
# Extract metadata
exiftool image.jpg

# Look for GPS coordinates
exiftool -gps* image.jpg

# Remove metadata (for opsec)
exiftool -all= image.jpg
```

### analysis: Google Dorking

Perform the documented Google Dorking step.

Documented artifact:
# Limit to domain
site:target.com

# Find specific file types
filetype:pdf confidential
filetype:sql password

# Directory listings
intitle:"index of"

# Admin pages
inurl:admin

# Leaked credentials
"password" filetype:log

# Config files
filetype:env DB_PASSWORD

# Backup files
filetype:bak OR filetype:backup

# Combine operators
site:target.com filetype:pdf intext:confidential

### analysis: WHOIS

DomainTools ICANN Lookup

```bash
whois example.com
```

### analysis: DNS

Perform the documented DNS step.

```bash
# DNS records
dig example.com ANY
nslookup -type=any example.com

# Zone transfer (if allowed)
dig axfr @ns1.example.com example.com

# Subdomain enumeration
subfinder -d example.com
```

### analysis: GitHub

Perform the documented GitHub step.

**Expected:** # Search in code
password filename:.env
api_key extension:json

### analysis: IP/Network

Perform the documented IP/Network step.

```bash
# IP geolocation
curl ipinfo.io/{target_ip}

# Shodan search
shodan search "hostname:target.com"
```

## Source

- Repository: `ByamB4/Common-CTF-Challenges`
- Path: `osint/README.md`
- Commit: `fa3d3f5fd43e723c163ef2fe568c6c724091745f`
- URL: https://github.com/ByamB4/Common-CTF-Challenges/blob/fa3d3f5fd43e723c163ef2fe568c6c724091745f/osint/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
