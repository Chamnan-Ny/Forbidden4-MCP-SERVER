# DNS Rebinding

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79B02EA63FA3385B`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: DNS Rebinding/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/DNS%20Rebinding/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Tools Methodology Protection Bypasses 0.0.0.0 CNAME localhost References

## Concept

Tools Methodology Protection Bypasses 0.0.0.0 CNAME localhost References

## Objective

Reproduce the documented solution for DNS Rebinding and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CNAME
- localhost

## Tools

dig

## Phases

### analysis: CNAME

We can use DNS CNAME records to bypass a DNS protection solution that blocks all internal IP addresses. Since our response will only return a CNAME of an internal server, the rule filtering internal IP addresses will not be applied. Then, the local, internal DNS server will resolve the CNAME.

```bash
dig cname.example.com +noall +answer
; > DiG 9.11.3-1ubuntu1.15-Ubuntu > example.com +noall +answer
;; global options: +cmd
cname.example.com.            381     IN      CNAME   target.local.
```

**Expected:** return a CNAME of an internal server, the rule filtering internal IP addresses will not be applied.

### analysis: localhost

We can use "localhost" as a DNS CNAME record to bypass filters blocking DNS responses containing 127.0.0.1.

```bash
dig www.example.com +noall +answer
; > DiG 9.11.3-1ubuntu1.15-Ubuntu > example.com +noall +answer
;; global options: +cmd
localhost.example.com.            381     IN      CNAME   localhost.
```

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `DNS Rebinding/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/DNS%20Rebinding/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
