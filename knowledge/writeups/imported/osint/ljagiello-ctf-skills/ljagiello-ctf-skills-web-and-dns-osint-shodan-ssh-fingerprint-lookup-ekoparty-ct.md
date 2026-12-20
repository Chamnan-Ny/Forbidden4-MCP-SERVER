# Web and DNS OSINT - Shodan SSH Fingerprint Lookup (EKOPARTY CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-746E7FA7D7C0417C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/web-and-dns.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#shodan-ssh-fingerprint-lookup-ekoparty-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `domain_investigation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Discover the real IP behind a Tor hidden service or CDN by searching Shodan for the service's SSH fingerprint.

## Concept

Apply the documented Shodan SSH Fingerprint Lookup (EKOPARTY CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Shodan SSH Fingerprint Lookup (EKOPARTY CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Discover the real IP behind a Tor hidden service or CDN by searching Shodan for the service's SSH fingerprint.
- Shodan SSH Fingerprint Lookup (EKOPARTY CTF 2016)

## Phases

### analysis: Recognize Shodan SSH Fingerprint Lookup (EKOPARTY CTF 2016)

Discover the real IP behind a Tor hidden service or CDN by searching Shodan for the service's SSH fingerprint.

### exploitation: Shodan SSH Fingerprint Lookup (EKOPARTY CTF 2016)

Apply the documented shodan ssh fingerprint lookup (ekoparty ctf 2016) technique with challenge-specific parameters and inspect the result.

```bash
# Step 1: Get SSH fingerprint from target
ssh-keyscan -t rsa target.onion 2>/dev/null | ssh-keygen -lf - -E md5
# Or use a dedicated scanner:
# pip install ssh-audit
ssh-audit target.onion

# Step 2: Extract the fingerprint hash
# e.g., MD5:ab:cd:ef:12:34:56:78:90:ab:cd:ef:12:34:56:78:90

# Step 3: Search Shodan for matching fingerprint
# Via API:
import shodan
api = shodan.Shodan('YOUR_API_KEY')
results = api.search('ssh.fingerprint:"ab:cd:ef:12:34:56:78:90:ab:cd:ef:12:34:56:78:90"')
for result in results['matches']:
    print(f"IP: {result['ip_str']}")
    print(f"Port: {result['port']}")
    print(f"Banner: {result['data'][:200]}")

# Via Shodan CLI:
shodan search 'ssh.fingerprint:"ab:cd:ef:12:34:56:78:90"'

# Via web: https://www.shodan.io/search?query=ssh.fingerprint:%22...%22

# Also works with TLS certificate fingerprints:
# shodan search 'ssl.cert.fingerprint:"SHA256_HASH"'
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/web-and-dns.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#shodan-ssh-fingerprint-lookup-ekoparty-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
