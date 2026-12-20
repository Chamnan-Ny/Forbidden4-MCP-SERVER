# Basic SSRF against the local server

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82B0BECE2101B22F`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Server-Side-Request-Forgery/SSRF-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Request-Forgery/SSRF-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Basic SSRF against the local server! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Basic SSRF against the local server! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Basic SSRF against the local server and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Let's view one of those products detail: In here, we can see that users are allowed to check the stock. Let's click the Check stock button, and intercept the request via Burp Suite: When we clicked the Check stock button, it'll send a POST request to /product/stock, with parameter stockApi and it's value is interesting: URL decoded: As you can see, it's sending a request to an internal API. What if I change the domain to localhost, and forward the request? Oh! It displays the home pag

Documented artifact:
http://stock.weliketoshop.net:8080/product/stock/check?productId=1&storeId=1

### exploitation: Exploitation (command 2)

Home page: Let's view one of those products detail: In here, we can see that users are allowed to check the stock. Let's click the Check stock button, and intercept the request via Burp Suite: When we clicked the Check stock button, it'll send a POST request to /product/stock, with parameter stockApi and it's value is interesting: URL decoded: As you can see, it's sending a request to an internal API. What if I change the domain to localhost, and forward the request? Oh! It displays the home pag

Documented artifact:
http://localhost/admin/delete?username=carlos

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Server-Side-Request-Forgery/SSRF-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Server-Side-Request-Forgery/SSRF-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
