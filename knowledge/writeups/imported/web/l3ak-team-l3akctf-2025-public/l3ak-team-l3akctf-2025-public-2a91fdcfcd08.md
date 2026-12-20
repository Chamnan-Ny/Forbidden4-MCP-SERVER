# DNSFrenzy - L3akCTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-89B8BA2293D6FFBA`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: web/DNSFrenzy/solution/writeup.md
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/web/DNSFrenzy/solution/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

The goal is to somehow cache your internal domain to resolve to 127.0.0.1. However, the resolver explicitly ensures that this does not happen. There are numerous issues with the resolver to allow for the intended exploit chain to occur. The most outstanding issue is that the resolver doesn't verify the sender of the response to its DNS query. This means that if we are able to respond faster than the intended server, we should be able to redirect the resolver towards our own DNS server to carry out the rest of the query. This seems to be the case as well since there is a time.sleep(1) before sending the DNS request to the actual server. The resolver does check if the TXID of the response is t

## Concept

The goal is to somehow cache your internal domain to resolve to 127.0.0.1. However, the resolver explicitly ensures that this does not happen. There are numerous issues with the resolver to allow for the intended exploit chain to occur. The most outstanding issue is that the resolver doesn't verify the sender of the response to its DNS query. This means that if we are able to respond faster than the intended server, we should be able to redirect the resolver towards our own DNS server to carry out the rest of the query. This seems to be the case as well since there is a time.sleep(1) before sending the DNS request to the actual server. The resolver does check if the TXID of the response is t

## Objective

Reproduce the documented solution for DNSFrenzy - L3akCTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

The goal is to somehow cache your internal domain to resolve to 127.0.0.1. However, the resolver explicitly ensures that this does not happen. There are numerous issues with the resolver to allow for the intended exploit chain to occur. The most outstanding issue is that the resolver doesn't verify the sender of the response to its DNS query. This means that if we are able to respond faster than the intended server, we should be able to redirect the resolver towards our own DNS server to carry o

```py
self.update_cache(query.questions[0].qname, final_ip)
```

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `web/DNSFrenzy/solution/writeup.md`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/web/DNSFrenzy/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
