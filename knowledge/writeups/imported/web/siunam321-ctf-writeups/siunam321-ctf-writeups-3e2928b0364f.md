# SSRF with blacklist-based input filter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44D5759CEE7CDFB1`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Server-Side-Request-Forgery/SSRF-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Request-Forgery/SSRF-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SSRF with blacklist-based input filter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SSRF with blacklist-based input filter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SSRF with blacklist-based input filter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Phases

### exploitation: Exploitation

Home page: In the previous labs, we found that the stock check feature has a Server-Side Request Forgery(SSRF) vulnerability: We clicked the Check stock button, it'll send a POST request to /product/stock, with parameter stockApi, and it's value is interesting: URL decoded: Now, what if I change the domain to localhost? It gets blocked. How about 127.0.0.1? Same. To bypass this filter, we can use refer to HackTricks: Let's use 127.1: Hmm... Still getting blocked. Maybe the application is checkin

Documented artifact:
http://stock.weliketoshop.net:8080/product/stock/check?productId=1&storeId=1

### exploitation: Exploitation

Home page: In the previous labs, we found that the stock check feature is vulnerable to Server-Side Request Forgery(SSRF). When we clicked the Check stock button, it'll send a POST request to /product/stock, with parameter stockApi, and it's value is interesting. URL decoded: Now, what if I change the domain to localhost? Hmm... The host must be stock.weliketoshop.net. To bypass that, we can use @: The application didn't block us. Next, we can use the # to create an HTML anchor: However, this ti

Documented artifact:
http://stock.weliketoshop.net:8080/product/stock/check?productId=1&storeId=1

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Server-Side-Request-Forgery/SSRF-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Request-Forgery/SSRF-3/README.md
- Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Request-Forgery/SSRF-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
