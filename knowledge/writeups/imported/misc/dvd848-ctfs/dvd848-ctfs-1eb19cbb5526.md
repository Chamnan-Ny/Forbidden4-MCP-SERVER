# Who do I Trust

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE5272B9B248304E`
> Repository: Dvd848/CTFs
> Original path: 2019_TAMUctf/Who_do_I_Trust.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Who_do_I_Trust.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2019 TAMUctf
**Difficulty:** 

## Description

Who issued the certificate to tamuctf.com? (Not in standard <REDACTED_FLAG> format)

## Concept

Who issued the certificate to tamuctf.com? (Not in standard <REDACTED_FLAG> format)

## Objective

Reproduce the documented solution for Who do I Trust and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:

## Tools

curl

## Phases

### exploitation: Solution:

We can use curl to determine the CN of the certificate issuer.

```bash
root@kali:/media/sf_CTFs/tamu# curl -vI https://tamuctf.com
* Rebuilt URL to: https://tamuctf.com/
*   Trying {target_ip}...
* TCP_NODELAY set
* Connected to tamuctf.com ({target_ip}) port 443 (#0)
* ALPN, offering h2
* ALPN, offering http/1.1
* successfully set certificate verify locations:
*   CAfile: none
  CApath: /etc/ssl/certs
* (304) (OUT), TLS handshake, Client hello (1):
* (304) (IN), TLS handshake, Server hello (2):
* TLSv1.2 (IN), TLS handshake, Certificate (11):
* TLSv1.2 (IN), TLS handshake, Server key exchange (12):
* TLSv1.2 (IN), TLS handshake, Server finished (14):
* TLSv1.2 (OUT), TLS handshake, Client key exchange (16):
* TLSv1.2 (OUT), TLS change cipher, Client hello (1):
* TLSv1.2 (OUT), TLS handshake, Finished (20):
* TLSv1.2 (IN), TLS handshake, Finished (20):
* SSL connection using TLSv1.2 / ECDHE-RSA-CHACHA20-POLY1305
* ALPN, server accepted to use http/1.1
* Server certificate:
*  subject: CN=tamuctf.com
*  start date: Feb  4 22:49:02 2019 GMT
*  expire date: May  5 22:49:02 2019 GMT
*  subjectAltName: host "tamuctf.com" matched cert's "tamuctf.com"
*  issuer: C=US; O=Let's Encrypt; CN=Let's Encrypt Authority X3
*  SSL certificate verify ok.
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_TAMUctf/Who_do_I_Trust.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Who_do_I_Trust.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
