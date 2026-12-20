# Excessive trust in client-side controls

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA8D1D02DF7429FF`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `csrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Excessive trust in client-side controls! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Excessive trust in client-side controls! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Excessive trust in client-side controls and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Login as user wiener: Let's go to the /cart page: As you can see, we only have $100 store credit. In the lab background, we need to buy the product Lightweight l33t leather jacket: Let's click view detail: Now, we can click the Add to cart button, and intercept the request via Burp Suite: When we clicked that button, it'll send a POST request to /cart with parameter: productId=1, redir=PRODUCT, quantity=1, and price=133700. Let's forward that request, and go to /cart page: In here, we

**Expected:** we see that the product has been added to our cart.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
