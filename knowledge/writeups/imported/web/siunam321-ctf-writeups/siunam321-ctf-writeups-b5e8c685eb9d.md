# SSRF with filter bypass via open redirection vulnerability

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28BB8E2177D2850C`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Server-Side-Request-Forgery/SSRF-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Request-Forgery/SSRF-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SSRF with filter bypass via open redirection vulnerability! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SSRF with filter bypass via open redirection vulnerability! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SSRF with filter bypass via open redirection vulnerability and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Phases

### exploitation: Exploitation

Home page: In the previous labs, we found that the stock check feature is vulnerable to Server-Side Request Forgery(SSRF). This time however, we couldn't supply our own domain: URL decoded: Let's take a step back. In the product page, we also can see a New product link: Hmm... The path parameter might vulnerable to open redirect! Let's test it: It indeed redirect me to my website! Can confirm it's vulnerable to open redirect. Let's chain those vulnerabilities: Open redirect -> SSRF Payload: Nice

```bash
/product/stock/check?productId=1&storeId=1
```

### exploitation: Exploitation (command 2)

Home page: In the previous labs, we found that the stock check feature is vulnerable to Server-Side Request Forgery(SSRF). This time however, we couldn't supply our own domain: URL decoded: Let's take a step back. In the product page, we also can see a New product link: Hmm... The path parameter might vulnerable to open redirect! Let's test it: It indeed redirect me to my website! Can confirm it's vulnerable to open redirect. Let's chain those vulnerabilities: Open redirect -> SSRF Payload: Nice

```bash
/product/nextProduct?currentProductId=1&path=http://{target_ip}:8080/admin
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Server-Side-Request-Forgery/SSRF-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Request-Forgery/SSRF-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
