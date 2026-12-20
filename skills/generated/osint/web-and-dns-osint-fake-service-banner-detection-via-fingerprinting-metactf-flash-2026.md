---
id: web-and-dns-osint-fake-service-banner-detection-via-fingerprinting-metactf-flash-2026
name: Web and DNS OSINT - Fake Service Banner Detection via Fingerprinting (MetaCTF Flash 2026)
description: (O-Syn-T): A port appears open on a standard service port (e.g., 22/SSH), but the service behind it is not what it claims. A basic SYN scan reports the port as open, but service version detection reveals a fake or custom banner containing the flag.
category: osint
triggers: [fake service banner detection via fingerprinting metactf fla, general, osint, web, dns, fake, service, banner, detection, fingerprinting]
tools: [nmap, curl, netcat, openssl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: ljagiello-ctf-skills-web-and-dns-osint-fake-service-banner-detection-via-fingerp
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web and DNS OSINT - Fake Service Banner Detection via Fingerprinting (MetaCTF Flash 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-web-and-dns-osint-fake-service-banner-detection-via-fingerprinting-m-0b5c3bb.json` (`TECH-C931C94AA917718B`)
**Source validation:** `imported`

## When to use

- Fake Service Banner Detection via Fingerprinting (MetaCTF Flash 2026)
- general
- osint

## Steps

### 1. Recognize Fake Service Banner Detection via Fingerprinting (MetaCTF Flash 2026)

(O-Syn-T): A port appears open on a standard service port (e.g., 22/SSH), but the service behind it is not what it claims. A basic SYN scan reports the port as open, but service version detection reveals a fake or custom banner containing the flag.

### 2. Fake Service Banner Detection via Fingerprinting (MetaCTF Flash 2026)

Apply the documented fake service banner detection via fingerprinting (metactf flash 2026) technique with challenge-specific parameters and inspect the result.

```bash
# Step 1: Basic port scan finds port 22 open
nmap -sS target.ctf
# PORT   STATE SERVICE
# 22/tcp open  ssh

# Step 2: Service version fingerprinting reveals the deception
nmap -sV -sC target.ctf -p 22
# PORT   STATE SERVICE VERSION
# 22/tcp open  ssh?
# |_banner: 

# Step 3: Or simply connect with netcat to read the banner
nc target.ctf 22
# 

# Alternative: use curl or openssl for TLS-wrapped banners
echo "" | timeout 3 nc -w 3 target.ctf 22
```

## Placeholders to review

`PORT`, `STATE`, `SERVICE`, `VERSION`, `TLS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
